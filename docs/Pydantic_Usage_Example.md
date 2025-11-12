I have created the Pydantic models based on the JSON structure you provided. The models are in `src/tpp/models.py`.

You can now use these models to parse the Notion API response. Here's an example of how you might use them in your `notion_access.py` file:

```python
from tpp.models import NotionAPIResponse
from tpp.setting import settings
from notion_client import Client

if __name__ == '__main__':
    notion_api_key = settings.NOTION_API_KEY
    database_id = settings.NOTION_DATABASE_ID

    client = Client(auth=notion_api_key)

    response_json = client.databases.query(database_id=database_id)

    # Parse the JSON response using the Pydantic model
    parsed_response = NotionAPIResponse(**response_json)

    # You can now access the data in a type-safe way
    for page in parsed_response.results:
        # This is a simplified example, you might need to handle cases where the title or status is not present
        if page.properties.project_name and page.properties.project_name['title']:
            print(f'Page Title: {page.properties.project_name["title"][0]["text"]["content"]}')
        if page.properties.status and page.properties.status['status']:
            print(f'Status: {page.properties.status["status"]["name"]}')
        print('---')
```
