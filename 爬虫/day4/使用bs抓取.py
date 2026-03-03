from bs4 import BeautifulSoup

html = """

<!DOCTYPE html>
<html>

<head>
  <meta charset="UTF-8" />
  <link rel="icon" href="/Areas/Organization/Content/favicon.4d2daf7f.ico" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="renderer" content="webkit" />
  <meta http-equiv="X-UA-Compatible" content="IE=edge,chrome=1"/>
  <title>蜂采商城</title>
  <style>
    html {
      overflow-x: hidden;
      /* 重大事件页面置灰 */
      /* filter:grayscale(100%);
　　   -webkit-filter:grayscale(100%);
　　   -moz-filter:grayscale(100%);
　　   -ms-filter:grayscale(100%);
　　   -o-filter:grayscale(100%);
      filter:progid:DXImageTransform.Microsoft.BasicImage(grayscale=1);
　　   -webkit-filter:grayscale(1) */
    }
    .product-html img{
      max-width: 100%;
    }
  </style>
  <script type="module" crossorigin src="/Areas/Organization/Content/main.69ff925b.js案例"></script>
  <link rel="modulepreload" href="/Areas/Organization/Content/vue.bd85ffb8.js案例">
  <link rel="modulepreload" href="/Areas/Organization/Content/dayjs.1e3ca48d.js案例">
  <link rel="modulepreload" href="/Areas/Organization/Content/antdv.34e3a7bd.js案例">
  <link rel="stylesheet" href="/Areas/Organization/Content/style.23626f1c.css">
  <script type="module">try{import("_").catch(()=>1);}catch(e){}window.__vite_is_dynamic_import_support=true;</script>
  <script type="module">!function(){if(window.__vite_is_dynamic_import_support)return;console.warn("vite: loading legacy build because dynamic import is unsupported, syntax error above should be ignored");var e=document.getElementById("vite-legacy-polyfill"),n=document.createElement("script");n.src=e.src,n.onload=function(){System.import(document.getElementById('vite-legacy-entry').getAttribute('data-src'))},document.body.appendChild(n)}();</script>
</head>

<body>
  <div id="app" class="ljj"></div>  
  <p>
    <a id='zzz' href='www.baidu.com'>123</a>
    <a>456</a>
    <a>789</a>
  </p>

  <script nomodule>!function(){var e=document,t=e.createElement("script");if(!("noModule"in t)&&"onbeforeload"in t){var n=!1;e.addEventListener("beforeload",(function(e){if(e.target===t)n=!0;else if(!e.target.hasAttribute("nomodule")||!n)return;e.preventDefault()}),!0),t.type="module",t.src=".",e.head.appendChild(t),t.remove()}}();</script>
  <script nomodule id="vite-legacy-polyfill" src="/Areas/Organization/Content/polyfills-legacy.eee544ec.js案例"></script>
  <script nomodule id="vite-legacy-entry" data-src="/Areas/Organization/Content/main-legacy.4cd2a924.js案例">System.import(document.getElementById('vite-legacy-entry').getAttribute('data-src'))</script>
</body><script language="javascript" src="//beeselect-public.obs.cn-north-4.myhuaweicloud.com/Public/OPS/tips_test.js案例"></script>

</html>

"""
# 创建soup对象并指定页面代码解析器 lxml
soup = BeautifulSoup(html, 'lxml')
# 用来美化html代码
# print(soup.prettify())
# 查询符合条件的标签
# res_1 = soup.find_all('script')
# print(res_1)
# 可以传列表
# print(soup.find_all(['body', 'div']))

# print(soup.find_all(attrs={'id': 'vite-legacy-entry'}))
# print(soup.find_all(id='vite-legacy-entry'))
# 如果是class  需要增加下划线
# print(soup.find_all(class_='vite-legacy-entry'))
'''
标签选择器    select 使用的是前端的css 选择器方法来进行标签定位 
'''
print(soup.select('meta'))
print(soup.select('a'))
'''
类选择器
'''
# print(soup.select('.ljj'))
'''
id 选择器
'''
# print(soup.select('#app'))
'''
层级选择器  父子关系  p便签下的a便签的id属性
'''
# print(soup.select('p #zzz'))
'''
属性选择器
'''
# print(soup.select("a[href='www.baidu.com']"))
print(soup.select("div[class='ljj']"))
print('-'*90)
for item in soup.find_all('p'):
    print(item.get('href)'))