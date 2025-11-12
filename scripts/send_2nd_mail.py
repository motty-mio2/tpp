import re

from tpp.gemini_client import GeminiClient
from tpp.models import NewPage
from tpp.notion_access import NotionClient, query_email
from tpp.setting import settings

gcc = GeminiClient(settings.GEMINI_API_KEY)

mail = "mail@example.com"

content = "先日のプロジェクトの更新です。猫の写真を添付しました。ご確認ください。"
ret = gcc.analyze_email(content)


client = NotionClient(settings.NOTION_API_KEY, settings.NOTION_DATABASE_ID)

# client.add_page(
#     NewPage(
#         name="New Task",
#         mail=["example@mail.com"],
#         summary="This is a new task created via the Notion API.",
#     )
# )
items = client.get_database_items()
if not items:
    exit(0)
em = query_email(items, "example@mail.com")

for r in em:
    # print(r)

    client.update_summary(
        page_id=em[0].id,
        summary=ret["summary"],
    )
