# 🤖 LangGraph + Google Gemini 리서치 자동화 보고서 생성기

> **LangGraph**의 노드-엣지 구조와 **Google Gemini 2.5 Flash**를 활용해  
> 주제를 자동으로 조사(Research)하고 핵심 요약 보고서(Summary)를 생성하는 프로젝트입니다.

---

## 📁 프로젝트 구조

```
LANGGRAPH_INTRO_20260708_S/
├── report_generator.py   # 🔥 LangGraph 보고서 자동화 메인 스크립트
├── test_gemini.py        # LangChain + Gemini 연동 테스트 스크립트
├── .env                  # API 키 환경변수 (⚠️ .gitignore에 의해 공유 차단됨)
├── .env.example          # API 키 설정 예시 파일 (GitHub 공유용)
├── .gitignore            # 민감 정보 파일 제외 설정
└── README.md             # 프로젝트 안내 문서
```

---

## 🛠️ 기술 스택

| 항목 | 내용 |
|------|------|
| **언어** | Python 3.14 |
| **AI 워크플로우** | LangGraph (StateGraph) |
| **LLM 프레임워크** | LangChain |
| **AI 모델** | Google Gemini 2.5 Flash |
| **API 키 관리** | python-dotenv (.env 파일) |

---

## 🔄 워크플로우 구조

```
[START]
   │
   ▼
[research 노드]  ──▶  Gemini가 입력 주제를 상세 조사 (리서치 결과 생성)
   │
   ▼
[summary 노드]   ──▶  리서치 결과를 세 줄 요약 보고서로 변환
   │
   ▼
[END] ──▶ 📄 최종 보고서 출력
```

### State (상태) 구조

```python
class ReportState(TypedDict):
    topic: str             # 조사할 주제
    research_result: str   # 1단계: 리서치 결과
    summary_result: str    # 2단계: 최종 요약 보고서
```

---

## ⚡ 빠른 시작

### 1. 패키지 설치

```bash
python -m pip install langgraph langchain-google-genai langchain-core python-dotenv
```

### 2. API 키 설정

프로젝트 루트에 `.env` 파일을 생성하고 아래 내용을 입력하세요:

```
GOOGLE_API_KEY=여기에_본인의_API_키_입력
```

> 🔑 API 키는 [Google AI Studio](https://aistudio.google.com/app/apikey)에서 **무료**로 발급받을 수 있습니다.

### 3. 실행

```bash
python report_generator.py
```

### 4. 예상 출력

```
=======================================================
  📄 리서치 자동화 보고서 생성기 시작!
  🔧 LangGraph + Google Gemini 2.5 Flash
=======================================================

🚀 주제: '2026년 AI 트렌드'

🔍 [리서치 중] 주제: '2026년 AI 트렌드' 조사를 시작합니다...
✅ [리서치 완료] 조사 결과를 수집했습니다.

📝 [요약 중] 핵심 내용을 세 줄로 요약하고 있습니다...
✅ [요약 완료] 보고서 생성이 완료되었습니다.

───────────────────────────────────────────────────────
📋 [세 줄 요약 보고서]

1. 2026년 AI는 멀티모달 생성형 AI와 엣지 AI, 자율형 에이전트가 
   본격 확산되며 AI 거버넌스의 중요성이 급증할 것입니다.
2. 핵심 기술로는 고도화된 파운데이션 모델, AI 정렬, 합성 데이터, 
   특수 목적 AI 반도체가 주목받을 것입니다.
3. AI는 헬스케어, 제조, 금융, 교육 전 산업을 변혁하는 핵심 동력으로 
   자리매김하며 윤리적 활용이 필수 과제가 될 것입니다.

=======================================================
  ✅ 보고서 생성 완료!
=======================================================
```

---

## 📚 핵심 코드 설명

### 1. State 정의

```python
from typing import TypedDict

class ReportState(TypedDict):
    topic: str             # 조사할 주제
    research_result: str   # 1단계: 리서치 결과
    summary_result: str    # 2단계: 최종 요약 보고서
```

### 2. 노드 구성

```python
# 노드 1: Research (조사)
def research_node(state: ReportState) -> ReportState:
    # Gemini가 topic에 대해 상세 조사
    ...

# 노드 2: Summary (요약)
def summary_node(state: ReportState) -> ReportState:
    # 리서치 결과를 세 줄 요약 보고서로 변환
    ...
```

### 3. LangGraph 그래프 구성

```python
from langgraph.graph import StateGraph, END

graph = StateGraph(ReportState)
graph.add_node("research", research_node)
graph.add_node("summary", summary_node)
graph.set_entry_point("research")
graph.add_edge("research", "summary")
graph.add_edge("summary", END)

app = graph.compile()

# 실행
final_state = app.invoke({"topic": "2026년 AI 트렌드", ...})
```

---

## 🔒 보안 주의사항

- `.env` 파일은 **절대 GitHub에 업로드하지 마세요**.
- `.gitignore`에 `.env`가 등록되어 있어 자동으로 제외됩니다.
- API 키 설정은 `.env.example` 파일을 참고하세요.
- API 키가 노출된 경우 즉시 [Google AI Studio](https://aistudio.google.com/app/apikey)에서 키를 재발급하세요.

---

## 📚 참고 자료

- [LangGraph 공식 문서](https://langchain-ai.github.io/langgraph/)
- [LangChain 공식 문서](https://python.langchain.com/)
- [LangChain Google Generative AI](https://python.langchain.com/docs/integrations/chat/google_generative_ai/)
- [Google AI Studio](https://aistudio.google.com/)
