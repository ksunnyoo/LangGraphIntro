# ============================================================
# 리서치 자동화 보고서 생성기
# LangGraph + Google Gemini (gemini-1.5-flash) 기반
# 구조: 주제 조사(Research) ➡️ 핵심 요약(Summary)
# ============================================================

import os
from dotenv import load_dotenv
from typing import TypedDict

from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# ─────────────────────────────────────────
# 1. 환경변수 로드 (.env 파일에서 API 키 읽기)
# ─────────────────────────────────────────
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("❌ GOOGLE_API_KEY가 설정되지 않았습니다. .env 파일을 확인해주세요.")

# ─────────────────────────────────────────
# 2. Gemini 모델 초기화
# ─────────────────────────────────────────
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.7,
)

# ─────────────────────────────────────────
# 3. State 정의 (그래프 전체에서 공유되는 상태)
# ─────────────────────────────────────────
class ReportState(TypedDict):
    topic: str             # 조사할 주제
    research_result: str   # 1단계: 리서치 결과
    summary_result: str    # 2단계: 최종 요약 보고서


# ─────────────────────────────────────────
# 4. 노드 정의
# ─────────────────────────────────────────

def research_node(state: ReportState) -> ReportState:
    """
    [노드 1] Research (조사)
    입력된 topic에 대해 Gemini가 상세하게 조사합니다.
    """
    topic = state["topic"]
    print(f"\n🔍 [리서치 중] 주제: '{topic}' 조사를 시작합니다...")

    prompt = f"""당신은 전문 리서처입니다.
다음 주제에 대해 최신 동향, 핵심 기술, 주요 기업/사례를 포함하여 상세하게 조사해주세요.

주제: {topic}

조사 결과를 구체적이고 풍부하게 작성해주세요 (500자 이상).
"""
    response = llm.invoke([HumanMessage(content=prompt)])
    research_result = response.content

    print("✅ [리서치 완료] 조사 결과를 수집했습니다.")
    return {"research_result": research_result}


def summary_node(state: ReportState) -> ReportState:
    """
    [노드 2] Summary (요약)
    리서치된 내용을 바탕으로 세 줄 요약 보고서를 생성합니다.
    """
    topic = state["topic"]
    research_result = state["research_result"]
    print("\n📝 [요약 중] 핵심 내용을 세 줄로 요약하고 있습니다...")

    prompt = f"""당신은 전문 보고서 작성자입니다.
아래 리서치 자료를 바탕으로, 핵심 내용을 **정확히 세 줄**로 요약한 보고서를 작성해주세요.

주제: {topic}

[리서치 자료]
{research_result}

[요약 보고서 작성 규칙]
- 반드시 세 줄(3문장)로만 작성할 것
- 각 줄은 번호(1., 2., 3.)로 시작할 것
- 핵심 트렌드, 주요 기술, 미래 전망을 각각 한 줄씩 담을 것
- 한국어로 작성할 것
"""
    response = llm.invoke([HumanMessage(content=prompt)])
    summary_result = response.content

    print("✅ [요약 완료] 보고서 생성이 완료되었습니다.")
    return {"summary_result": summary_result}


# ─────────────────────────────────────────
# 5. LangGraph 그래프 구성
# ─────────────────────────────────────────
def build_graph() -> StateGraph:
    """StateGraph를 구성하고 컴파일합니다."""
    graph = StateGraph(ReportState)

    # 노드 등록
    graph.add_node("research", research_node)
    graph.add_node("summary", summary_node)

    # 엣지(흐름) 연결: START ➡️ research ➡️ summary ➡️ END
    graph.set_entry_point("research")
    graph.add_edge("research", "summary")
    graph.add_edge("summary", END)

    return graph.compile()


# ─────────────────────────────────────────
# 6. 메인 실행
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  📄 리서치 자동화 보고서 생성기 시작!")
    print("  🔧 LangGraph + Google Gemini 1.5 Flash")
    print("=" * 55)

    # 그래프 빌드
    app = build_graph()

    # 초기 입력값 설정
    initial_state: ReportState = {
        "topic": "2026년 AI 트렌드",
        "research_result": "",
        "summary_result": "",
    }

    print(f"\n🚀 주제: '{initial_state['topic']}'")
    print("-" * 55)

    # 그래프 실행
    final_state = app.invoke(initial_state)

    # ─── 최종 결과 출력 ───
    print("\n" + "=" * 55)
    print("  📄 최종 보고서 결과")
    print("=" * 55)
    print(f"\n📌 주제: {final_state['topic']}\n")
    print("─" * 55)
    print("🔍 [리서치 결과]\n")
    print(final_state["research_result"])
    print("\n" + "─" * 55)
    print("📋 [세 줄 요약 보고서]\n")
    print(final_state["summary_result"])
    print("\n" + "=" * 55)
    print("  ✅ 보고서 생성 완료!")
    print("=" * 55)
