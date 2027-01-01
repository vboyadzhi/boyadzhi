from pathlib import Path
import json,sys,re
from lxml import html,etree
D=Path('dist')
import shutil
shutil.copytree('assets', D, dirs_exist_ok=True)
base=sys.argv[1].rstrip('/')
person={'@type':'Person','@id':base+'/#person','name':'Владислав Бояджи','alternateName':'Vladislav Boyadzhi','url':base+'/','image':base+'/boyadzhi.webp','sameAs':['https://t.me/boyadzhi'],'knowsAbout':['Кредитный скоринг','MLOps','Кредитные риски']}
src=Path('home.template')
if not src.exists():src.write_text((D/'index.html').read_text())
s=src.read_text()
pages=[('data-cost','Оценка эффективности платных данных в скоринге','Как понять, какие проверки можно сократить без потери качества кредитных решений?','Счёт за данные растёт быстрее объёма заявок. Сначала проверяю, сколько запросов приходится на одну выдачу, какие источники дублируют друг друга и как часто ответ приходит уже после решения.','Воспроизвожу порядок проверок на истории. Сравниваю действующую схему с вариантом, где дорогой запрос получают только заявки с неопределённым решением. Отдельно отмечаю сегменты, где нет наблюдений для надёжной оценки риска.','Карта стоимости проверок по этапам, варианты изменения очереди и план пилота с порогами остановки по просрочке и одобрению.','Разбор стоимости проверок'),
('limits','Анализ кредитных лимитов и отсрочки платежа','Кому из покупателей можно увеличить лимит и когда отсрочка съедает маржу?','Покупатели с одинаковым оборотом приносят разную прибыль. Один платит в срок, другой регулярно задерживает оплату и требует скидку.','Сопоставляю отгрузки, частичные оплаты и условия договоров. Считаю стоимость финансирования фактического остатка долга за каждый день. Сравниваю её с валовой прибылью и ожидаемыми потерями.','Таблица по покупателям с обоснованием пересмотра лимитов. Для каждого сегмента — сценарии изменения срока оплаты, цены и скидки за предоплату.','Методика пересмотра лимитов'),
('scoring','Аудит кредитного скоринга и ML-моделей','Как отличить ухудшение модели от изменений в составе заявок или ошибок в данных?','После обновления скоринга снизилась доля одобрений. Причина может быть в новых правилах, изменении потока заявок или расхождении расчётов на обучении и в рабочей системе.','Сравниваю решения на одной выборке, проверяю версии моделей и правил. Затем сопоставляю признаки на момент принятия решения. Просрочку сравниваю только для выдач с одинаковым сроком наблюдения.','Список причин с подтверждающими данными, приоритет исправлений и набор показателей для мониторинга. Если вывод требует эксперимента, отдельно описываю его условия.','Как проходит аудит скоринга')]
urls=[]
def save(path,doc,title,desc):
 u=base+'/'+path;urls.append(u)
 schema={'@context':'https://schema.org','@graph':[person,{'@type':'Service' if path else 'ProfilePage','url':u,'name':title,'description':desc,('provider' if path else 'mainEntity'):{'@id':person['@id']}}]}
 meta=f'<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{u}"><meta name="robots" content="index,follow,max-image-preview:large">'
 if not path: meta+='<meta name="google-site-verification" content="Oi2LQGQJSbimNJwfOMNOOfKcVmvDlgZHxcx4ZWBEanQ" />'
 if not path: meta+='<meta name="yandex-verification" content="15d682e83577598d" />'
 for k,v in dict(title=title,description=desc,url=u,image=person['image'],type='website',locale='ru_RU').items():meta+=f'<meta property="og:{k}" content="{v}">'
 meta+='<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>'
 doc=doc[:doc.index('<title>')]+meta+doc[doc.index('<link rel="stylesheet"'):]
 out=D/path/'index.html';out.parent.mkdir(exist_ok=True);out.write_text(doc)
for slug,title,q,problem,how,res,link in pages:
 a=s.index('</p>',s.index(['Сравню решения','Разберу историю','Проверю изменения'][len(urls)]))
 s=s[:a]+f'<br><a href="/{slug}/">{link}</a>'+s[a:]
 sub=s.split('<main>')[0].replace('href="style.css"','href="/style.css"').replace('href="#cases"','href="/#cases"').replace('href="#teaching"','href="/#teaching"')
 sub+=f'<section><article><h2><a href="/#work">Услуги</a></h2></article><article><h1 style="font-size:clamp(34px,4vw,56px)">{title}</h1><p>{q}</p><p>{problem}</p><h3>Как я проверяю гипотезу</h3><p>{how}</p><h3>Что получает команда</h3><p>{res}</p><a href="/#cases">Проекты из моей практики</a></article></section><section id="contact">'+s.split('<section id="contact">')[1]
 save(slug+'/',sub,title+' — Владислав Бояджи',q)
save('',s,'Владислав Бояджи — аудит скоринга и ML-систем','Консультации для банков, финтеха и оптовой торговли. Проверка ML-моделей, анализ кредитных лимитов и затрат на данные. Кейсы и презентации.')
(D/'robots.txt').write_text(''.join('User-agent: '+x+'\nAllow: /\n\n' for x in ['OAI-SearchBot','PerplexityBot','*'])+'Sitemap: '+base+'/sitemap.xml\n')
(D/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>')
etree.parse(str(D/'sitemap.xml'))
for f in D.rglob('*.html'):
 d=html.parse(str(f));assert len(d.xpath('//h1'))==1
 json.loads(d.xpath('//script/text()')[0])
 for x in d.xpath('//a/@href|//img/@src|//link[@rel="stylesheet"]/@href'):
  if ':' in x:continue
  path,_,frag=x.partition('#');dest=D/path.lstrip('/') if path else f
  if dest.is_dir():dest=dest/'index.html'
  assert dest.exists(),x
  if frag:assert html.parse(str(dest)).xpath('//*[@id=$n]',n=frag),x
print(urls)
