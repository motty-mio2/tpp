from tpp.gemini_client import GeminiClient
from tpp.models import NewPage
from tpp.notion_access import NotionClient, query_email
from tpp.setting import settings

gcc = GeminiClient(settings.GEMINI_API_KEY)

mail = "mail@example.com"
content = "はじめまして。新しいプロジェクトの提案書を添付いたします。ご確認のほどよろしくお願いいたします。"
ret = gcc.analyze_email(content)


print(ret)

n = NotionClient(settings.NOTION_API_KEY, settings.NOTION_DATABASE_ID)


if ret and ret["new"]:
    n.add_page(
        properties=NewPage(
            name=ret["title"],
            mail=[mail],
            summary=ret["summary"],
        )
    )
# else:
#     items = n.get_database_items()
#     if not items:
#         exit(0)
#     ret = query_email(items, mail)

#     for r in ret:
#         print(r.id)

#         n.update_summary(
#             page_id=ret[0].id,
#             summary=gcc.update_summary(
#                 old_summary=r.properties.summary.get("rich_text", [{}])[0].get(
#                     "text", ""
#                 )
#                 if r.properties.summary.get("rich_text")
#                 else "",
#                 new_info=ret["summary"],
#             )["summary"],
#         )

#     n.update_page()
