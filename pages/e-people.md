---
layout: page
title: 참여기관
subtitle: Participating Institutions
permalink: /people/
---
{% comment %} 내용은 _data/people.yml 에서 읽는다. {% endcomment %}

XBody 과제에는 다음 기관이 참여한다.

{% include xb_org_list.liquid orgs=site.data.people.orgs %}
