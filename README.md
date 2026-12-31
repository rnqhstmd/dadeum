<div align="center">

<img src="docs/assets/mascot.svg" width="180" alt="베레모를 쓰고 붓을 든 도트 캐릭터">

# dadeum

### AI가 만든 화면, 다 비슷하지 않나요?

[![소개 페이지](https://img.shields.io/badge/GitHub%20Pages-%EC%86%8C%EA%B0%9C%20%ED%8E%98%EC%9D%B4%EC%A7%80-D97757?style=for-the-badge&logo=github&logoColor=white)](https://rnqhstmd.github.io/dadeum/)

</div>

뻔한 문구, 똑같은 카드 세 장, 뭘 눌러야 할지 모르겠는 버튼. AI에게 화면을 맡기면 흔히 이렇게 나옵니다. "더 예쁘게"라고 다시 시키면 시키지 않은 곳까지 바뀝니다.

다듬(dadeum)은 Claude Code와 Codex에서 쓰는 디자인 플러그인입니다. 어디가 왜 어색한지부터 짚고, 여러 군데를 고쳤으면 전후를 나란히 보여 준 뒤 고른 것만 반영합니다.

## 설치

Claude Code

```text
/plugin marketplace add rnqhstmd/dadeum
/plugin install dadeum@dadeum
```

Codex

```text
codex plugin marketplace add rnqhstmd/dadeum
codex plugin add dadeum@dadeum
```

설치한 뒤 Claude Code는 다시 시작하고, Codex는 새 대화를 엽니다.

새로 만들 때도, 있는 걸 고치거나 점검만 할 때도 `design` 하나만 부르면 됩니다. Claude Code에서는 `/dadeum:design`, Codex에서는 `$dadeum:design`입니다. Claude Code에서는 이름을 붙이지 않고 "이 화면 점검만 해줘"라고 말해도 됩니다.

예전 이름은 zhuzh입니다. 그 이름으로 설치했다면 [넘어오는 방법](docs/guide.md#zhuzh에서-넘어올-때)을 보세요. 따로 있던 `redesign`은 `design`에 합쳤습니다. `/dadeum:redesign`으로 불러도 같은 곳으로 이어집니다.

## 이렇게 씁니다

| 시키면 | 하는 일 |
|---|---|
| `/dadeum:design` 대시보드 AI 티만 줄여줘 | 어디가 왜 어색한지 짚고 그 화면만 고칩니다. 데이터와 기능은 그대로 둡니다 |
| `/dadeum:design` 모바일에서 장바구니까지 점검만 해줘 | 원본은 건드리지 않고 막히는 곳과 고칠 방향을 정리해 줍니다 |
| `/dadeum:design` 사내 협업 툴 소개 페이지 | 누가 왜 볼 페이지인지 먼저 묻고, 방향을 정한 다음 만듭니다 |
| `/dadeum:design` 출시를 알리는 15초 세로 영상 | 장면과 자막 시간을 잡고 영상으로 뽑습니다 |

## 어떻게 돌아가나

```text
design                   새로 만들지, 고칠지, 점검만 할지 요청을 보고 정한다
│                        그다음 아래에서 필요한 단계만 거친다
├─ design-research       모르는 것만 조사한다. 사용자, 경쟁사, 사례
├─ design-strategy       방향이 안 정해졌으면 안을 내고 고르게 한다
├─ creative-production   고른 방향으로 만든다. 화면, 그래픽, 브랜드, 영상
└─ creative-review       목표에 맞는지, 완성도는 어떤지 따로 검사한다
```

이미 정해진 건 다시 묻지 않고, 한 군데만 고쳐 달라고 하면 거기만 고칩니다.

알아서 판단해 고친 곳이 두 군데 이상이면 [전후 비교 페이지](docs/guide.md#작업-범위와-사용자-판단)를 띄웁니다. 세부 판단을 맡겼을 때도 같습니다. 항목마다 이전과 이후 중 하나를 고르고 메모를 남기면 그대로 반영하고, 마지막으로 한 번 더 확인받습니다. 고르지 않고 전후만 보고 싶으면 그렇게 말하면 됩니다.

결과물은 HTML, PNG, MP4, `.pen` 시안, 문서 중 요청한 형식으로 나옵니다. MP4에는 Remotion이나 FFmpeg, `.pen`에는 pencil MCP가 필요합니다.

## 문서

[사용 안내](docs/guide.md) · [유지보수](docs/codex-skill-maintenance.md) · [외부 규칙 출처와 라이선스](docs/guide.md#외부-규칙-출처와-라이선스)
