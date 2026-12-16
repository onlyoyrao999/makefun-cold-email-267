import os

ENTRY = """COLD EMAIL FORMULA (fill {{...}}, send)

SUBJECT (pick 1):
1) {{first_name}}, quick idea for {{company}}
2) Saw {{trigger}} — worth a look?
3) {{pain}}, without the extra headcount
4) 2-min idea for {{company}}

Hi {{first_name}},

Saw {{trigger}} at {{company}} — congrats. Teams at that stage usually hit {{pain}}, and it quietly costs {{cost}}.

We help teams like {{proof_company}} fix that with {{product}}: {{one_line_benefit}}. They saw {{proof}} in {{proof_time}}, no rip-and-replace.

Worth a look? I can show you exactly how it'd work for {{company}} in 15 minutes {{time}} — or send a 2-min teardown first, your call.

Reply "send" and I'll share it. Not a priority? Say so and I'll close the loop.

— {{your_name}}, {{product}}
P.S. I'll tailor it to {{team}} — name your #1 bottleneck.

FOLLOW-UP (day 3, same thread):
{{first_name}} — floating this up. Want the 2-min teardown of how {{company}} could cut {{pain}}, or should I check back next quarter?
"""

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
