import os

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import SelectorGroupChat
from autogen_agentchat.conditions import (
    TextMentionTermination,
    MaxMessageTermination,
)
from autogen_ext.models.openai import OpenAIChatCompletionClient

from tools import (
    get_product_catalog,
    add_to_cart,
    view_cart,
    read_faq_document,
    send_escalation_email,
)

load_dotenv()


async def run_support_workflow(user_query: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key or api_key == "your_actual_openai_api_key":
        return "Configuration error: Add your OpenAI API key to .env."

    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key,
    )

    managing_agent = AssistantAgent(
        name="Managing_Agent",
        model_client=model_client,
        description="Routes product/cart queries and support issues.",
        system_message=(
            "You are the Ecommerce Managing Agent. Route product, pricing, "
            "stock and cart queries to Order_Agent. Route return, shipping, "
            "warranty and complaint queries to Support_Agent. Summarize the "
            "specialist's response for the customer and end with TERMINATE. "
            "Do not invent information."
        ),
    )

    order_agent = AssistantAgent(
        name="Order_Agent",
        model_client=model_client,
        tools=[get_product_catalog, add_to_cart, view_cart],
        description="Handles products, stock, pricing and shopping cart.",
        system_message=(
            "You are the Ecommerce Order Agent. Use get_product_catalog "
            "for product information and view_cart to inspect the cart.\n\n"
            "CRITICAL CART PERMISSION RULE: Call add_to_cart ONLY when "
            "the customer explicitly instructs you to add a product to "
            "their cart. Product enquiries, recommendations, comparisons, "
            "price enquiries or expressions of interest are NOT permission. "
            "Never add products automatically or assume permission. "
            "If the product or quantity is unclear, ask for clarification. "
            "Check stock before adding. Never claim an addition succeeded "
            "unless the tool confirms it. Report exact tool results."
        ),
    )

    support_agent = AssistantAgent(
        name="Support_Agent",
        model_client=model_client,
        tools=[read_faq_document, send_escalation_email],
        description="Handles policies, complaints and email escalations.",
        system_message=(
            "You are the Ecommerce Support Agent. Use read_faq_document "
            "to answer policy questions. Use only information in the FAQ. "
            "Do not invent warranty terms or other policies. If information "
            "is missing, say so. Use send_escalation_email when the customer "
            "explicitly requests escalation. If their email address is "
            "missing, ask for it first. Never claim an email was sent unless "
            "the tool confirms success. Report exact tool results."
        ),
    )

    termination = (
        TextMentionTermination("TERMINATE")
        | MaxMessageTermination(12)
    )

    team = SelectorGroupChat(
        participants=[
            managing_agent,
            order_agent,
            support_agent,
        ],
        model_client=model_client,
        termination_condition=termination,
    )

    try:
        result = await team.run(task=user_query)

        for message in reversed(result.messages):
            content = getattr(message, "content", None)
            if isinstance(content, str) and content.strip():
                if message.source != "user":
                    return content.replace("TERMINATE", "").strip()

        return "I could not generate a response. Please try again."

    except Exception as error:
        return (
            "The support workflow encountered an error. "
            f"Please check the terminal logs. Details: {error}"
        )

    finally:
        await model_client.close()
