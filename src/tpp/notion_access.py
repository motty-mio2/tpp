from notion_client import Client

from tpp.models import NewPage, NotionAPIResponse, Page, Properties


class NotionClient:
    def update_summary(self, page_id: str, summary: str):
        """
        ページ本文（children/paragraphブロック）をappend（追記）する
        :param page_id: 更新対象ページのID
        :param summary: 新しい本文内容
        """
        print(f"Appending to Notion page {page_id} children (summary block): {summary}")
        try:
            self.notion.blocks.children.append(
                block_id=page_id,
                children=[
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {"type": "text", "text": {"content": summary}}
                            ]
                        },
                    }
                ],
            )
            print("Children (summary) appended successfully.")
        except Exception as e:
            print(f"Error appending children (summary) in Notion: {e}")

    def add_page(self, properties: NewPage):
        """
        Notionデータベースに新しいページ（タスク）を追加する。
        :param properties: Notion APIのページ作成用プロパティ(dict)。
        例: {
            "Name": {"title": [{"text": {"content": "タイトル"}}]},
            "Tags": {"multi_select": [{"name": "New"}]},
            ...
        }
        """
        print(f"Adding new page to Notion with properties: {properties}")
        try:
            create_args = {
                "parent": {"database_id": self.database_id},
                "properties": {
                    "Project name": {"title": [{"text": {"content": properties.name}}]},
                    "mail": {"multi_select": [{"name": m} for m in properties.mail]},
                },
            }
            if properties.summary:
                create_args["children"] = [
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {"content": properties.summary},
                                }
                            ]
                        },
                    }
                ]
            self.notion.pages.create(**create_args)
            print("Page created successfully.")
        except Exception as e:
            print(f"Error creating page in Notion: {e}")

    def update_page(self, page_id: str, properties: Properties):
        """
        Notionページのプロパティを型安全なmodels.Propertiesで受け取り、dictに変換してAPIに渡す。
        :param page_id: 更新対象ページのID
        :param properties: 更新するプロパティ（models.Properties型）
        """
        prop_dict = properties.dict(by_alias=True, exclude_none=True)
        print(f"Updating Notion page {page_id} with properties: {prop_dict}")
        try:
            self.notion.pages.update(page_id=page_id, properties=prop_dict)
            print("Page updated successfully.")
        except Exception as e:
            print(f"Error updating page in Notion: {e}")

    def __init__(self, notion_api_key: str, database_id: str):
        self.notion = Client(auth=notion_api_key)
        self.database_id = database_id

    def get_datasource_id(self) -> str | None:
        try:
            database = self.notion.databases.retrieve(database_id=self.database_id)
            return database.get("data_sources", None)[0]["id"]
        except Exception as e:
            print(f"Error retrieving Notion database: {e}")
            return None

    def get_database_items(self) -> NotionAPIResponse | None:
        dsid = self.get_datasource_id()
        if not dsid:
            return None
        try:
            response = self.notion.data_sources.query(data_source_id=dsid)
            return NotionAPIResponse(**response)
        except Exception as e:
            print(f"Error querying Notion database: {e}")
            return None


def query_email(db: NotionAPIResponse, mail: str) -> list[Page]:
    ret = []
    for r in db.results:
        # print(r.properties)
        for m in r.properties.mail["multi_select"]:
            if m["name"] == mail:
                ret.append(r)

    return ret


if __name__ == "__main__":
    from tpp.models import NotionAPIResponse
    from tpp.setting import settings

    notion_api_key = settings.NOTION_API_KEY
    database_id = settings.NOTION_DATABASE_ID

    client = NotionClient(notion_api_key, database_id)

    client.add_page(
        NewPage(
            name="New Task",
            mail=["example@mail.com"],
            summary="This is a new task created via the Notion API.",
        )
    )
    items = client.get_database_items()
    if not items:
        exit(0)
    ret = query_email(items, "example@mail.com")

    for r in ret:
        # print(r)

        client.update_summary(
            page_id=ret[0].id,
            summary="Updated summary via Notion API.",
        )

    # if not parsed_response:
    #     print("No data retrieved from Notion.")
    #     exit(1)
