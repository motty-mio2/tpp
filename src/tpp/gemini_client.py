import json
import os

import google.generativeai as genai

from tpp.setting import settings


class GeminiClient:
    def __init__(self, api_key):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("models/gemini-2.5-flash")

    def analyze_email(self, email_content):
        prompt = f"""
        以下のメールの内容を要約し、そのメールが「新規タスク」または「既存タスクへの返信」のどちらに分類されるかを判断してください。
        返信の場合は、どのタスクに関連するかを特定するためのキーワードも抽出してください。

        出力は以下のJSON形式でお願いします。
        そのまま、pythonでparseできるように、code blockなどのquoteは不要です

        new は、これは既存のタスクへの返信メールであれば false、新規タスクのメールであれば true としてください。

        {{
            "title": "プロジェクトのタイトル",
            "summary": "メールの要約",
            "new": true | false,
            "keywords_for_reply": ["関連キーワード1", "関連キーワード2"] (返信の場合のみ)
        }}

        メール内容:
        {email_content}
        """

        try:
            response = self.model.generate_content(prompt)
            lines = [
                line
                for line in response.text.splitlines()
                if not line.strip().startswith("```")
            ]
            json_str = "\n".join(lines).strip()
            # Assuming the response text is directly the JSON string
            return json.loads(json_str)
        except Exception as e:
            print(f"Error analyzing email with Gemini: {e}")
            return None

    def update_summary(self, old_summary, new_info):
        prompt = f"""
        以下の古い要約を、新しい情報に基づいて更新してください。

        古い要約: {old_summary}
        新しい情報: {new_info}

            以下のJSON形式で出力してください。

        {{
            "summary": "更新された要約"
        }}

        """

        try:
            response = self.model.generate_content(prompt)
            lines = [
                line
                for line in response.text.splitlines()
                if not line.strip().startswith("```")
            ]
            json_str = "\n".join(lines).strip()
            # Assuming the response text is directly the JSON string
            return json.loads(json_str)
        except Exception as e:
            print(f"Error updating summary with Gemini: {e}")
            return None

    def list_models(self):
        print("Available Gemini Models:")
        for m in genai.list_models():
            if "generateContent" in m.supported_generation_methods:
                print(m.name)


if __name__ == "__main__":
    # This part is for testing the GeminiClient independently
    # You would need to set GEMINI_API_KEY in your environment or .env file

    # Load API key from environment variable
    gemini_api_key = settings.GEMINI_API_KEY

    if not gemini_api_key:
        print(
            "GEMINI_API_KEY not set. Please set it in your .env file or environment variables."
        )
    else:
        print("Gemini Client Test:")
        client = GeminiClient(gemini_api_key)
        # client.list_models()

        test_email_new = """
        件名: 新規プロジェクト提案書
        本文:
        お世話になっております。
        先日お話ししました新規プロジェクトの提案書を添付いたしました。
        ご確認いただき、ご意見いただけますと幸いです。
        よろしくお願いいたします。
        """

        test_email_reply = """
        件名: Re: 新規プロジェクト提案書
        本文:
        〇〇様

        新規プロジェクト提案書、拝見いたしました。
        いくつか質問がございますので、後ほどお打ち合わせの時間をいただけますでしょうか。
        特に、予算の部分について詳細を確認したいです。

        よろしくお願いいたします。
        """

        print("\n--- Analyzing New Email ---")
        result_new = client.analyze_email(test_email_new)
        print(result_new)

        print("\n--- Analyzing Reply Email ---")
        result_reply = client.analyze_email(test_email_reply)
        print(result_reply)
