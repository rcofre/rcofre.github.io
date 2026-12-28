---
layout: archive
title: "Publications"
permalink: /publications/
author_profile: true
---

<p>Also on <a href="{{ site.author.googlescholar }}">Google Scholar</a>.</p>

{% assign by_year = site.publications | sort: "date" | reverse | group_by_exp: "p", "p.date | date: '%Y'" %}
{% for year in by_year %}
<h2 class="pub-year" id="y{{ year.name }}">{{ year.name }}</h2>
<ul class="pub-list">
{% for pub in year.items %}{% include publication-item.html hide_year=true %}{% endfor %}
</ul>
{% endfor %}
