import random
from datetime import datetime

openings = [
    "🚀 Exciting developments in",
    "💡 Let's talk about",
    "🌟 The future of",
    "📈 Why",
    "🔥 Trending today:"
]

insights = [
    "is transforming industries worldwide.",
    "is creating new opportunities for professionals.",
    "helps businesses improve productivity and efficiency.",
    "is becoming an essential skill for future careers.",
    "is driving innovation and growth across sectors."
]

calls_to_action = [
    "What are your thoughts on this?",
    "Have you experienced this in your work?",
    "How do you see this evolving in the future?",
    "Share your opinion in the comments below.",
    "Let's discuss your perspective."
]

hashtags = [
    "#AI", "#Technology", "#Innovation",
    "#Business", "#Leadership",
    "#DigitalTransformation", "#Learning",
    "#CareerGrowth", "#FutureOfWork"
]

print("=== Automatic LinkedIn Post Generator ===")
topic = input("Enter a topic: ")

opening = random.choice(openings)
insight = random.choice(insights)
cta = random.choice(calls_to_action)

selected_hashtags = " ".join(random.sample(hashtags, 5))

post = f"""
{opening} {topic}!

{topic} {insight}

Professionals and organizations that embrace change and continuous learning are better positioned for success.

Key Takeaway:
✅ Stay informed
✅ Keep learning
✅ Adapt to new trends

{cta}

{selected_hashtags}

Generated on: {datetime.now().strftime("%d-%m-%Y %H:%M")}
"""

print("\n" + "="*50)
print("LINKEDIN POST")
print("="*50)
print(post)

save = input("\nSave post to file? (y/n): ")

if save.lower() == "y":
    filename = "linkedin_post.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(post)
    print(f"Post saved as {filename}")