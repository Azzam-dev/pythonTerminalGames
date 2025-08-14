# Rock–Paper–Scissors (Arabic words input, English identifiers)

import random

# ---------- Utilities ----------

def line():
    print("\n" + "-" * 60)

def ensure_input(prompt_text, allowed):
    """تتحقق من أن الإدخال ضمن القيم المسموحة."""
    choice = input(prompt_text).strip()
    while choice not in allowed:
        choice = input("❌ اختيار غير صحيح! جرّب: " + " / ".join(allowed) + ": ").strip()
    return choice

# ---------- Core ----------

def to_choice(arabic_word):
    """تحويل الكلمة العربية إلى قيمة داخلية."""
    mapping = {
        "حجره": "rock",
        "ورقه": "paper",
        "مقص": "scissors"
    }
    return mapping.get(arabic_word)

def choice_label(choice_key):
    """اسم عربي + إيموجي للعرض."""
    labels = {
        "rock": "🪨 حجره",
        "paper": "📄 ورقه",
        "scissors": "✂️ مقص"
    }
    return labels[choice_key]

def winner(player, cpu):
    """تحديد الفائز في الجولة."""
    if player == cpu:
        return "tie"
    wins_over = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    return "player" if wins_over[player] == cpu else "cpu"

def play_rps():
    print("\n" + "=" * 60)
    print("🎮 لعبة: حجره – ورقه – مقص")
    print("=" * 60)
    print("اكتب: حجره 🪨 | ورقه 📄 | مقص ✂️")
    print("الفوز حسب القاعدة: حجره تهزم مقص، ورقه تهزم حجره، مقص يهزم ورقه.\n")

    player_score = 0
    cpu_score = 0
    rounds = 0
    options = ["حجره", "ورقه", "مقص"]

    while True:
        # إدخال اللاعب
        user_word = ensure_input("اختر (حجره/ورقه/مقص): ", options)
        player_choice = to_choice(user_word)

        # اختيار الكمبيوتر
        cpu_choice = random.choice(["rock", "paper", "scissors"])

        # عرض الاختيارين
        line()
        print(f"أنت اخترت: {choice_label(player_choice)}")
        print(f"الكمبيوتر اختار: {choice_label(cpu_choice)}")

        # نتيجة الجولة
        res = winner(player_choice, cpu_choice)
        rounds += 1
        if res == "tie":
            print("⚖️ تعادل!")
        elif res == "player":
            player_score += 1
            print("🏆 فزت في هذه الجولة!")
        else:
            cpu_score += 1
            print("💻 الكمبيوتر فاز في هذه الجولة!")

        # عرض النتيجة الإجمالية
        line()
        print(f"📊 النتيجة بعد {rounds} جولة: أنت {player_score} — {cpu_score} الكمبيوتر")

        # استمرار؟
        again = ensure_input("🔁 جولة أخرى؟ (نعم/لا): ", ["نعم", "لا"])
        if again == "لا":
            line()
            if player_score > cpu_score:
                print("🎉 مبروك! فزت بالمباراة.")
            elif player_score < cpu_score:
                print("🤖 الكمبيوتر فاز بالمباراة. حظًا أوفر!")
            else:
                print("⚖️ المباراة انتهت بالتعادل.")
            print(f"النتيجة النهائية: أنت {player_score} — {cpu_score} الكمبيوتر")
            break

# تشغيل اللعبة
if __name__ == "__main__":
    play_rps()