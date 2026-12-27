<div align="center">

# zhuzh

### AI가 만든 화면, 다 비슷하지 않나요?

<p><img src="docs/assets/demo.gif" width="800" alt="도트 애니메이션. 베레모를 쓴 도깨비불이 빵집 화면에서 뻔한 문구, 헷갈리는 버튼, 똑같은 카드 세 곳을 짚는다. 이전 화면과 이후 화면을 나란히 놓고 붓질로 고치자 커서가 이후를 고르고, 고른 화면만 남는다."></p>

</div>

뻔한 문구, 똑같은 카드 세 장, 뭘 눌러야 할지 모르겠는 버튼. AI에게 화면을 맡기면 흔히 이렇게 나옵니다. "더 예쁘게"라고 다시 시키면 시키지 않은 곳까지 바뀝니다.

zhuzh는 Claude Code와 Codex에서 쓰는 디자인 플러그인입니다. 어디가 왜 어색한지부터 짚고, 여러 군데를 고쳤으면 전후를 나란히 보여 준 뒤 고른 것만 반영합니다.

## 설치

Claude Code

```text
/plugin marketplace add rnqhstmd/zhuzh
/plugin install zhuzh@zhuzh
```

Codex

```text
codex plugin marketplace add rnqhstmd/zhuzh
codex plugin add zhuzh@zhuzh
```

있는 걸 고칠 때는 `redesign`, 새로 만들 때는 `design`을 부릅니다. Claude Code에서는 `/zhuzh:redesign`과 `/zhuzh:design`, Codex에서는 `$zhuzh:redesign`과 `$zhuzh:design`입니다.

## 실제 결과

플러그인 없이 "동네 베이커리 랜딩 페이지 만들어줘"라고 시킨 화면에 `/zhuzh:redesign AI 티만 줄여줘. 내용과 링크는 그대로`를 한 번 돌렸습니다.

| 이전 | 이후 |
|---|---|
| ![AI가 처음 만든 빵집 화면. 제목 위 영문 문구, 기울어진 스티커, 큰 숫자 세 개, 흘러가는 띠, 이모지 카드 세 장이 있다](docs/assets/before.png) | ![zhuzh로 손본 화면. 같은 내용이 한국어 제목, 한 줄 문장, 고정된 목록으로 정리됐다](docs/assets/after.png) |

제목 위 영문 문구와 스티커를 빼고, 큰 숫자 세 개는 한 줄로 줄였습니다. 흘러가던 띠는 멈춰 세우고, 이모지 카드 세 장은 목록으로 바꿨습니다. 메뉴와 가격, 영업시간, 링크 12개는 그대로입니다.

## 이렇게 씁니다

| 시키면 | 하는 일 |
|---|---|
| `/zhuzh:redesign` 대시보드 AI 티만 줄여줘 | 어디가 왜 어색한지 짚고 그 화면만 고칩니다. 데이터와 기능은 그대로 둡니다 |
| `/zhuzh:redesign` 모바일에서 장바구니까지 점검만 해줘 | 원본은 건드리지 않고 막히는 곳과 고칠 방향을 정리해 줍니다 |
| `/zhuzh:design` 사내 협업 툴 소개 페이지 | 누가 왜 볼 페이지인지 먼저 묻고, 방향을 정한 다음 만듭니다 |
| `/zhuzh:design` 출시를 알리는 15초 세로 영상 | 장면과 자막 시간을 잡고 영상으로 뽑습니다 |

## 어떻게 돌아가나

```text
redesign                 있는 디자인을 고친다. 점검만 하고 끝낼 수도 있다
design                   새로 만든다
│                        둘 다 아래에서 필요한 단계만 거친다
├─ design-research       모르는 것만 조사한다. 사용자, 경쟁사, 사례
├─ design-strategy       방향이 안 정해졌으면 안을 내고 고르게 한다
├─ creative-production   고른 방향으로 만든다. 화면, 그래픽, 브랜드, 영상
└─ creative-review       목표에 맞는지, 완성도는 어떤지 따로 검사한다
```

이미 정해진 건 다시 묻지 않고, 한 군데만 고쳐 달라고 하면 거기만 고칩니다.

알아서 판단해 고친 곳이 두 군데 이상이면 [전후 비교 페이지](docs/guide.md#작업-범위와-사용자-판단)를 띄웁니다. 항목마다 이전과 이후 중 하나를 고르고 메모를 남기면 그대로 반영하고, 마지막으로 한 번 더 확인받습니다.

결과물은 HTML, PNG, MP4, `.pen` 시안, 문서 중 요청한 형식으로 나옵니다. MP4에는 Remotion이나 FFmpeg, `.pen`에는 pencil MCP가 필요합니다.

## 문서

[사용 안내](docs/guide.md) · [유지보수](docs/codex-skill-maintenance.md) · [외부 규칙 출처와 라이선스](docs/guide.md#외부-규칙-출처와-라이선스) · [소개 페이지](https://rnqhstmd.github.io/zhuzh/)
