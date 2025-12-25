# AgentCore

基於 LangGraph 的 Agent 開發框架

## 概述

AgentCore 提供了一套可重用的基礎類別，用於快速構建基於 LangGraph 的 multi-agent 系統。

## 核心組件

- **BaseGraph** - 可重用的 LangGraph 狀態圖基礎類別
- **BaseSchema** - 定義圖結構的 schema 層
- **BaseTool** - Agent 工具的基礎類別
- **LLMClient** - LLM 呼叫的封裝

## 設計原則

- **職責分離**: Schema 負責宣告結構，Graph 負責實現 nodes
- **錯誤追蹤**: 內建錯誤路徑追蹤機制
- **可擴展性**: 透過繼承基礎類別來實現具體的 agents

## 使用方式
```python
from agentcore import BaseGraph, BaseSchema, LLMClient

# 定義你的 agent graph
class MyAgentGraph(BaseGraph):
    # 實現你的 nodes...
    pass
```

## 狀態

目前版本為初始開發階段，API 可能會有變動。

## 未來規劃

- 支援本地 LLM（Ollama）
- 使用 Pydantic 進行自文檔化
- 更完善的錯誤處理機制