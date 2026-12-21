# AI Prompt & Hook Studio

Original project by **MD MODASSIR AKHTAR**.

A small, dependency-free Python CLI that turns one topic into:
- a ready-to-paste prompt for AI tools (image, video, chat, thumbnail), and
- scroll-stopping hooks for Reels / Shorts / social posts.

## Which AI tools is it for, and how are they used?
- **AI image tools** (e.g. image generators): paste the `image` prompt to get a photorealistic, text-free visual for a post, pin or product.
- **AI video tools**: paste the `video` prompt for a vertical 9:16 clip with a strong first-2-seconds hook.
- **AI chat tools** (ChatGPT-style assistants): paste the `chat` prompt to get a simple step-by-step explanation with a checklist.
- **Thumbnail design**: paste the `thumbnail` prompt into an image tool for a bold, high-contrast thumbnail base.

No API key, no internet, no install needed - it only writes the prompt text; you paste it into whichever AI tool you already use.

## Usage
```bash
python3 prompt_studio.py "budget planner" --tool image
python3 prompt_studio.py "christmas coloring pages" --tool video --hooks 3
python3 prompt_studio.py "freelancing for beginners" --tool chat
```

## Example output
```
=== IMAGE PROMPT ===
Photorealistic scene about budget planner, rich detail, natural light, big clear subject, no text, no watermark, 4k

=== HOOKS ===
- Stop scrolling - budget planner in 10 seconds
- 3 mistakes killing your budget planner results
```

## License
MIT - free to use and modify.
