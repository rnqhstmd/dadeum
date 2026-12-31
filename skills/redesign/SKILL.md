---
name: redesign
description: dadeum:design으로 통합된 이전 진입 이름이다. $dadeum:redesign 또는 /dadeum:redesign으로 직접 호출했을 때만 쓰고, 그 밖의 디자인 요청은 dadeum:design을 사용한다.
argument-hint: "[개선 대상 한 줄 설명]"
disable-model-invocation: true
---

# Dadeum Redesign — dadeum:design으로 통합됨

이 이름은 이전 호출과의 호환을 위해 남아 있다. 절차는 모두 dadeum:design에 있다.

1. [dadeum:design의 SKILL.md](../design/SKILL.md)를 읽고 그 경로 판정부터 적용한다.
2. 이 이름으로 호출됐다는 사실은 기존 디자인을 다루는 요청일 가능성이 높다는 단서로만 쓴다. 경로는 요청 내용으로 정한다.
3. 그 파일을 읽지 못하면 실패한 경로와 증상을 보고하고 멈춘다. 추측으로 디자인 작업을 진행하지 않는다.
