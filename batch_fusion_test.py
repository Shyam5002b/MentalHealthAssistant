# batch_fusion_test.py
"""
Batch script to feed multiple test cases into the fusion agent using the new fuse_agents_with_inputs function.
"""
from fusion_agent.main import fuse_agents_with_inputs

# List of test cases
TEST_CASES = [
    {
        "text": "I feel overwhelmed and anxious about my workload.",
        "wearable": {"avg_HR": 98, "avg_sleep_duration": 6, "avg_sleep_efficiency": 0.7, "avg_waso": 60, "daily_steps": 3500, "daily_calories": 1600}
    },
    {
        "text": "Today was a good day, I enjoyed spending time with friends.",
        "wearable": {"avg_HR": 72, "avg_sleep_duration": 8, "avg_sleep_efficiency": 0.9, "avg_waso": 30, "daily_steps": 8000, "daily_calories": 2200}
    },
    {
        "text": "I'm exhausted and can't seem to focus on anything.",
        "wearable": {"avg_HR": 88, "avg_sleep_duration": 5, "avg_sleep_efficiency": 0.6, "avg_waso": 80, "daily_steps": 2000, "daily_calories": 1300}
    },
    {
        "text": "I'm feeling calm and relaxed after meditation.",
        "wearable": {"avg_HR": 65, "avg_sleep_duration": 7, "avg_sleep_efficiency": 0.95, "avg_waso": 20, "daily_steps": 6000, "daily_calories": 1800}
    },
    {
        "text": "My heart is racing and I can't stop worrying.",
        "wearable": {"avg_HR": 110, "avg_sleep_duration": 6, "avg_sleep_efficiency": 0.65, "avg_waso": 70, "daily_steps": 2500, "daily_calories": 1400}
    },
    {
        "text": "I feel sad and unmotivated today.",
        "wearable": {"avg_HR": 80, "avg_sleep_duration": 6, "avg_sleep_efficiency": 0.75, "avg_waso": 55, "daily_steps": 3000, "daily_calories": 1500}
    },
    {
        "text": "I'm excited about my upcoming vacation!",
        "wearable": {"avg_HR": 78, "avg_sleep_duration": 8, "avg_sleep_efficiency": 0.92, "avg_waso": 25, "daily_steps": 9000, "daily_calories": 2300}
    },
    {
        "text": "I had trouble sleeping last night and feel tired.",
        "wearable": {"avg_HR": 85, "avg_sleep_duration": 4, "avg_sleep_efficiency": 0.5, "avg_waso": 100, "daily_steps": 1500, "daily_calories": 1200}
    },
    {
        "text": "I'm frustrated with my progress and feel stuck.",
        "wearable": {"avg_HR": 90, "avg_sleep_duration": 5, "avg_sleep_efficiency": 0.6, "avg_waso": 85, "daily_steps": 2200, "daily_calories": 1350}
    },
    {
        "text": "I feel peaceful and content right now.",
        "wearable": {"avg_HR": 70, "avg_sleep_duration": 7, "avg_sleep_efficiency": 0.93, "avg_waso": 22, "daily_steps": 7000, "daily_calories": 1900}
    },
    {
        "text": "I just finished a marathon and feel accomplished but exhausted.",
        "wearable": {"avg_HR": 135, "avg_sleep_duration": 6, "avg_sleep_efficiency": 0.85, "avg_waso": 40, "daily_steps": 25000, "daily_calories": 3500}
    },
    {
        "text": "I've been feeling isolated and haven't talked to anyone in days.",
        "wearable": {"avg_HR": 76, "avg_sleep_duration": 5, "avg_sleep_efficiency": 0.6, "avg_waso": 90, "daily_steps": 800, "daily_calories": 1100}
    },
    {
        "text": "My anxiety is manageable today, and I was able to focus at work.",
        "wearable": {"avg_HR": 82, "avg_sleep_duration": 7, "avg_sleep_efficiency": 0.88, "avg_waso": 35, "daily_steps": 5000, "daily_calories": 1800}
    },
    {
        "text": "I feel energetic after a healthy breakfast and a morning run.",
        "wearable": {"avg_HR": 90, "avg_sleep_duration": 8, "avg_sleep_efficiency": 0.95, "avg_waso": 15, "daily_steps": 7000, "daily_calories": 2100}
    },
    {
        "text": "I'm struggling with grief after losing a loved one.",
        "wearable": {"avg_HR": 100, "avg_sleep_duration": 4, "avg_sleep_efficiency": 0.5, "avg_waso": 120, "daily_steps": 1200, "daily_calories": 900}
    },
    {
        "text": "I feel bored and restless, nothing excites me lately.",
        "wearable": {"avg_HR": 74, "avg_sleep_duration": 6, "avg_sleep_efficiency": 0.7, "avg_waso": 60, "daily_steps": 2000, "daily_calories": 1400}
    },
    {
        "text": "I am motivated and set new goals for my career.",
        "wearable": {"avg_HR": 80, "avg_sleep_duration": 7, "avg_sleep_efficiency": 0.9, "avg_waso": 25, "daily_steps": 6000, "daily_calories": 2000}
    },
    {
        "text": "I had a panic attack this afternoon but recovered after talking to a friend.",
        "wearable": {"avg_HR": 120, "avg_sleep_duration": 5, "avg_sleep_efficiency": 0.65, "avg_waso": 80, "daily_steps": 3000, "daily_calories": 1600}
    },
    {
        "text": "I'm content with my progress in therapy and feel hopeful.",
        "wearable": {"avg_HR": 68, "avg_sleep_duration": 8, "avg_sleep_efficiency": 0.97, "avg_waso": 10, "daily_steps": 7500, "daily_calories": 1950}
    },
    {
        "text": "I feel physically ill and emotionally drained after a week of stress.",
        "wearable": {"avg_HR": 105, "avg_sleep_duration": 4, "avg_sleep_efficiency": 0.55, "avg_waso": 110, "daily_steps": 1000, "daily_calories": 1000}
    },
]

if __name__ == "__main__":
    for i, case in enumerate(TEST_CASES, 1):
        print(f"\n--- Running test case {i} ---")
        fuse_agents_with_inputs(case["text"], case["wearable"])
