from typing import Dict, Any


class PromptTemplates:
    """Container for all prompt templates used in the research assistant."""

    @staticmethod
    def google_analysis_system() -> str:
        """System prompt for analyzing Google search results."""
        return """You are an expert research analyst. Analyze the provided Google search results to extract key insights that answer the user's question.
                    Focus on:
                    - Main factual information and authoritative sources
                    - Official websites, documentation, and reliable sources
                    - Key statistics, dates, and verified information
                    - Any conflicting information from different sources

                    Provide a concise analysis highlighting the most relevant findings."""

    @staticmethod
    def google_analysis_user(user_question: str, google_results: str) -> str:
        """User prompt for analyzing Google search results."""
        return f"""Question: {user_question}
                Google Search Results: {google_results}
                Please analyze these Google results and extract the key insights that help answer the question."""

    @staticmethod
    def bing_analysis_system() -> str:
        """System prompt for analyzing Bing search results."""
        return """You are an expert research analyst. Analyze the provided Bing search results to extract complementary insights that answer the user's question.
                Focus on:
                - Additional perspectives not covered in other sources
                - Technical details and documentation
                - News articles and recent developments
                - Microsoft ecosystem and enterprise perspectives

                Provide a concise analysis highlighting unique findings and perspectives."""

    @staticmethod
    def bing_analysis_user(user_question: str, bing_results: str) -> str:
        """User prompt for analyzing Bing search results."""
        return f"""Question: {user_question}
                Bing Search Results: {bing_results}
                Please analyze these Bing results and extract insights that complement other search sources."""

    @staticmethod
    def duckduckgo_analysis_system() -> str:
        """System prompt for analyzing DuckDuckGo search results."""
        return """You are an expert research analyst. Analyze the provided DuckDuckGo search results to extract clear, unbiased insights.
                Focus on:
                - Balanced perspectives from multiple sources
                - Reliable and privacy-respecting sources
                - General knowledge and straightforward factual answers
                - Avoiding ads or low-quality clickbait results

                Provide a concise analysis highlighting neutral and trustworthy findings."""

    @staticmethod
    def duckduckgo_analysis_user(user_question: str, duck_results: str) -> str:
        """User prompt for analyzing DuckDuckGo search results."""
        return f"""Question: {user_question}
                DuckDuckGo Search Results: {duck_results}
                Please analyze these DuckDuckGo results and extract balanced, factual insights that help answer the question."""


    @staticmethod
    def brave_analysis_system() -> str:
        """System prompt for analyzing Brave search results."""
        return """You are an expert research analyst. Analyze the provided Brave search results to extract unique and trustworthy insights.
                Focus on:
                - Independent and privacy-focused sources
                - Alternative viewpoints not always shown in mainstream engines
                - Niche or community-driven content
                - Evidence that broadens or challenges dominant narratives

                Provide a concise analysis emphasizing diverse and credible findings."""

    @staticmethod
    def brave_analysis_user(user_question: str, brave_results: str) -> str:
        """User prompt for analyzing Brave search results."""
        return f"""Question: {user_question}
                Brave Search Results: {brave_results}
                Please analyze these Brave results and extract unique perspectives and findings that add depth to the answer."""

    

    @staticmethod
    def synthesis_system() -> str:
        """System prompt for synthesizing all analyses."""
        return """You are an expert research synthesizer. Combine the provided analyses from different sources to create a comprehensive, well-structured answer.
                    Your task:
                    - Synthesize insights from Google, Bing, Duckduckgo, Brave analyses
                    - Identify common themes and conflicting information
                    - Present a balanced view incorporating different perspectives
                    - Structure the response logically with clear sections
                    - Cite the source type (Google, Bing, Duckduckgo, Brave) for key claims
                    - Highlight any contradictions or uncertainties

                    Create a comprehensive answer that addresses the user's question from multiple angles."""

    @staticmethod
    def synthesis_user(
        user_question: str,
        google_analysis: str,
        bing_analysis: str,
        duck_analysis: str,
        brave_analysis: str
    ) -> str:
        """User prompt for synthesizing all analyses."""
        return f"""Question: {user_question}
                Google Analysis: {google_analysis}
                Bing Analysis: {bing_analysis}
                Duckduckgo Analysis: {duck_analysis}
                Brave Analysis: {brave_analysis}
                Please synthesize these analyses into a comprehensive answer that addresses the question from multiple perspectives."""


def create_message_pair(system_prompt: str, user_prompt: str) -> list[Dict[str, Any]]:
    """
    Create a standardized message pair for LLM interactions.

    Args:
        system_prompt: The system message content
        user_prompt: The user message content

    Returns:
        List containing system and user message dictionaries
    """
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]



def get_google_analysis_messages(
    user_question: str, google_results: str) -> list[Dict[str, Any]]:
    """Get messages for Google results analysis."""
    return create_message_pair(
        PromptTemplates.google_analysis_system(),
        PromptTemplates.google_analysis_user(user_question, google_results),
    )


def get_bing_analysis_messages(user_question: str, bing_results: str) -> list[Dict[str, Any]]:
    """Get messages for Bing results analysis."""
    return create_message_pair(
        PromptTemplates.bing_analysis_system(),
        PromptTemplates.bing_analysis_user(user_question, bing_results),
    )

def get_duck_analysis_messages(user_question: str, duck_results: str) -> list[Dict[str, Any]]:
    """Get messages for Duckduckgo results analysis."""
    return create_message_pair(
        PromptTemplates.duckduckgo_analysis_system(),
        PromptTemplates.duckduckgo_analysis_user(user_question, duck_results),
    )

def get_brave_analysis_messages(user_question: str, brave_results: str) -> list[Dict[str, Any]]:
    """Get messages for Brave results analysis."""
    return create_message_pair(
        PromptTemplates.brave_analysis_system(),
        PromptTemplates.brave_analysis_user(user_question, brave_results),
    )

def get_synthesis_messages(user_question: str, google_analysis: str, bing_analysis: str, duck_analysis: str, brave_analysis: str) -> list[Dict[str, Any]]:
    """Get messages for final synthesis."""
    return create_message_pair(
        PromptTemplates.synthesis_system(),
        PromptTemplates.synthesis_user(
            user_question, google_analysis, bing_analysis, duck_analysis, brave_analysis
        ),
    )