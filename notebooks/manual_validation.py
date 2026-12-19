
import pandas as pd
from pathlib import Path

# Store manually verified customer reviews
manual_data = [
    {
        "app_name": "ChatGPT_OpenAI",
        "content": "The app saves time and stress",
        "human_sentiment": "Positive"
    },
    {
        "app_name": "ChatGPT_OpenAI",
        "content": "I can't describe this to you with a simple statement or even paragraph, so i just highly suggest that you check this out. I was having mental problems before talking to it.",
        "human_sentiment": "Positive"
    },
    {
        "app_name": "ChatGPT_OpenAI",
        "content": "Rất thông minh và biết dẫn dắt câu chuyện để mở rộng về các lĩnh vực liên quan câu hỏi ban đầu",
        "human_sentiment": "Unclear"
    },
    {
        "app_name": "ChatGPT_OpenAI",
        "content": "really helpfull worth for using and giving time to this app and larning somthung new . but there is a problem with pic search not so major . give it a try",
        "human_sentiment": "Mixed"
    },
    {
        "app_name": "ChatGPT_OpenAI",
        "content": "voice chat not coming in my phone. all setting is good. but voice chat micro logo not coming. pleease help",
        "human_sentiment": "Negative"
    },
    {
        "app_name": "Claude_AI",
        "content": "very much touchable and information also....,............. i really appreciate but lack of Info and also sometimes wrong answer provide..................... ...",
        "human_sentiment": "Mixed"
    },
    {
        "app_name": "Claude_AI",
        "content": "Gives hard numbers and data. Other ai are vague.",
        "human_sentiment": "Positive"
    },
    {
        "app_name": "Claude_AI",
        "content": "Without question, the smartest AI chat bot anywhere, in my experience.",
        "human_sentiment": "Positive"
    },
    {
        "app_name": "Claude_AI",
        "content": "Extremely better than ChatGPT. Just lack one things and that's a White background. A light-yellowish background is causing problem in my eye. If you can provide a White background, it would be GOAT.",
        "human_sentiment": "Mixed"
    },
    {
        "app_name": "Claude_AI",
        "content": "it's a fantastic app and very clever model, but in voice mode, I get cut off and then the remainder gets responded to automatically before I can say anything again. it's as if my speech is getting cut in half and then sequentially processed.",
        "human_sentiment": "Mixed"
    },
    {
        "app_name": "Google_Gemini",
        "content": "bad",
        "human_sentiment": "Negative"
    },
    {
        "app_name": "Google_Gemini",
        "content": "to many query unsuccessful problem i request you goggle please solve this problem",
        "human_sentiment": "Negative"
    },
    {
        "app_name": "Google_Gemini",
        "content": "damn",
        "human_sentiment": "Unclear"
    },
    {
        "app_name": "Google_Gemini",
        "content": "very fast working and use for dobt and Problems",
        "human_sentiment": "Positive"
    },
    {
        "app_name": "Google_Gemini",
        "content": "An informative and problem solving app .",
        "human_sentiment": "Positive"
    },
    {
        "app_name": "Microsoft_Copilot",
        "content": "ai is a burden to the world it seems with the small thing it does but the massive impact it has on life and the planet",
        "human_sentiment": "Negative"
    },
    {
        "app_name": "Microsoft_Copilot",
        "content": "intuitive quick response and no lag time in thinking",
        "human_sentiment": "Positive"
    },
    {
        "app_name": "Microsoft_Copilot",
        "content": "it is I don't care she don't care to lock it",
        "human_sentiment": "Unclear"
    },
    {
        "app_name": "Microsoft_Copilot",
        "content": "love it but sometimes it's getting crazy",
        "human_sentiment": "Mixed"
    },
    {
        "app_name": "Microsoft_Copilot",
        "content": "Es la mejor IA de todas. Aunque cuando le pido hacer documento se produce un error y no me llega la ficha para descargar el archivo, pero por lo demás está muy bien!!😍🥰",
        "human_sentiment": "Mixed"
    }




]

# Convert the data into a DataFrame
manual_df = pd.DataFrame(manual_data)

# Display the data
print(manual_df)

# Save manually verified reviews
project_folder = Path(__file__).resolve().parent.parent

output_folder = project_folder / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "manual_validation.csv"

manual_df.to_csv(output_file, index=False)

print("\nManual validation dataset saved successfully!")
print("Saved location:", output_file)
