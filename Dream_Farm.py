# لعبة: مزرعة الأحلام (Identifiers in English only)
# الهدف: خلال ٥ أيام اجمع ٢٠ عملة على الأقل أو ٣ منتجات حصاد.

import random  # للعشوائية

# ---------- Utilities ----------

def line():
    """طباعة فاصل جمالي."""
    print("\n" + "-" * 60)

def ensure_input(prompt_text, allowed):
    """
    يضمن أن الإدخال أحد القيم المسموحة (يدعم الأرقام العربية والإنجليزية).
    """
    arabic_to_english = {
        "٠": "0",
        "١": "1",
        "٢": "2",
        "٣": "3",
        "٤": "4",
        "٥": "5",
        "٦": "6",
        "٧": "7",
        "٨": "8",
        "٩": "9",
    }

    choice = input(prompt_text).strip()
    if choice in arabic_to_english:
        choice = arabic_to_english[choice]

    while choice not in allowed:
        choice = input("❌ اختيار غير صحيح! جرّب: " + "/".join(allowed) + ": ").strip()
        if choice in arabic_to_english:
            choice = arabic_to_english[choice]
    return choice

def show_status(day, energy, coins, seeds, harvest, feed):
    """عرض حالة اللاعب الحالية."""
    line()
    print(f"📅 اليوم: {day}/5 | ⚡️الطاقة: {energy} | 🪙 العملات: {coins} | 🌱 البذور: {seeds} | 🥕 الحصاد: {harvest} | 🐔 العلف: {feed}")
    line()

# ---------- Actions ----------

def do_planting(energy, seeds, harvest):
    if energy <= 0:
        print("😵 لا تملك طاقة كافية للزراعة اليوم.")
        return energy, seeds, harvest

    if seeds <= 0:
        print("🌱 لا تملك بذورًا! اذهب للسوق أولًا.")
        return energy, seeds, harvest

    energy -= 1
    print("🚜 تجهّز التربة وتسقي البذور...")
    roll = random.random()
    if roll < 0.2:
        print("🥀 للأسف، الجفاف ضرب محصولك اليوم. لا حصاد.")
    elif roll < 0.8:
        amount = random.randint(1, 2)
        harvest += amount
        seeds -= 1
        print(f"🌾 زراعة ناجحة! حصلت على {amount} منتج. (🥕 الإجمالي: {harvest})")
    else:
        amount = random.randint(2, 3)
        harvest += amount
        seeds -= 1
        print(f"🎉 حصاد وفير! حصلت على {amount} منتجات.")

    return energy, seeds, harvest

def do_poultry(energy, feed, harvest, coins):
    if energy <= 0:
        print("😵 لا تملك طاقة كافية لرعاية الدواجن اليوم.")
        return energy, feed, harvest, coins

    energy -= 1
    if feed > 0:
        feed -= 1
        roll = random.random()
        if roll < 0.6:
            harvest += 1
            print("🥚 الدجاج سعيد! حصلت على بيضة (تُحسب ضمن الحصاد).")
        else:
            earned = random.randint(2, 4)
            coins += earned
            print(f"💰 بعت بعض البيض! +{earned} عملات.")
    else:
        print("🐔 لا يوجد علف كافٍ… لا مكافآت اليوم.")

    return energy, feed, harvest, coins

def do_market(energy, coins, seeds, feed):
    if energy <= 0:
        print("😵 لا تملك طاقة كافية للذهاب إلى السوق اليوم.")
        return energy, coins, seeds, feed

    energy -= 1
    print("🏪 وصلت إلى السوق. الخيارات:")
    print("١ - شراء بذور (٢ عملات للوحدة)")
    print("٢ - شراء علف (١ عملة للوحدة)")
    print("٣ - لا شيء / رجوع")

    choice = ensure_input("ماذا تريد؟ (١/٢/٣): ", ["1", "2", "3"])

    if choice == "1":
        qty = input("كم بذرة تريد شراءها؟ أدخل رقمًا صحيحًا: ").strip()
        while not qty.isdigit():
            qty = input("❌ أدخل رقمًا صحيحًا: ").strip()
        qty = int(qty)
        cost = 2 * qty
        if cost <= coins:
            coins -= cost
            seeds += qty
            print(f"✅ تم الشراء: {qty} بذور مقابل {cost} عملات.")
        else:
            print("💸 لا تملك عملات كافية.")
    elif choice == "2":
        qty = input("كم وحدة علف تريد شراءها؟ أدخل رقمًا صحيحًا: ").strip()
        while not qty.isdigit():
            qty = input("❌ أدخل رقمًا صحيحًا: ").strip()
        qty = int(qty)
        cost = qty
        if cost <= coins:
            coins -= cost
            feed += qty
            print(f"✅ تم الشراء: {qty} علف مقابل {cost} عملات.")
        else:
            print("💸 لا تملك عملات كافية.")
    else:
        print("↩️ عدت من السوق بدون شراء.")

    return energy, coins, seeds, feed

def do_explore(energy, coins, harvest):
    if energy <= 0:
        print("😵 لا تملك طاقة كافية للاستكشاف اليوم.")
        return energy, coins, harvest

    energy -= 1
    roll = random.random()
    if roll < 0.25:
        gain = random.randint(1, 4)
        coins += gain
        print(f"🪙 وجدت كنزًا صغيرًا! +{gain} عملات.")
    elif roll < 0.5:
        loss = 1 if harvest > 0 else 0
        harvest -= loss
        if loss:
            print("🐛 حشرة أتلفت منتج حصاد واحد… (−١).")
        else:
            print("🐛 حشرات… لحسن الحظ لا حصاد لديك ليتلف.")
    elif roll < 0.8:
        gain = random.randint(2, 5)
        coins += gain
        print(f"🧳 تاجر متنقل اشترى منك أعشابًا! +{gain} عملات.")
    else:
        print("🍃 نزهة لطيفة… لا شيء يُذكر، لكن المزاج تحسّن!")

    return energy, coins, harvest

def sell_harvest(harvest, coins):
    if harvest <= 0:
        print("🥕 لا تملك ما تبيعه الآن.")
        return harvest, coins

    print(f"🧺 لديك {harvest} منتجات حصاد. كل واحد = ٣ عملات.")
    decision = ensure_input("هل تريد البيع الآن؟ (نعم/لا): ", ["نعم", "لا"])
    if decision == "نعم":
        gain = harvest * 3
        coins += gain
        print(f"💰 تم البيع! ربحت {gain} عملات.")
        harvest = 0
    else:
        print("📦 احتفظت بالحصاد لوقت لاحق.")
    return harvest, coins

# ---------- Win/Lose ----------

def check_end(day, coins, harvest):
    if day < 5:
        return None
    return "win" if (coins >= 20 or harvest >= 3) else "lose"

# ---------- Main Loop ----------

def play():
    day = 1
    max_energy = 3
    energy = max_energy
    coins = 5
    seeds = 2
    harvest = 0
    feed = 1

    print("\n" + "=" * 60)
    print("🌾 أهلاً بك في لعبة: مزرعة الأحلام 👩🏻‍🌾👨🏽‍🌾")
    print("=" * 60)
    print("هدفك خلال ٥ أيام: اجمع ٢٠ عملة أو ٣ منتجات حصاد على الأقل.\n")

    while True:
        show_status(day, energy, coins, seeds, harvest, feed)

        print("ماذا تريد أن تفعل اليوم؟")
        print("١ - الزراعة 🚜")
        print("٢ - رعاية الدواجن 🐔")
        print("٣ - السوق 🏪")
        print("٤ - الاستكشاف 🍃")
        print("٥ - بيع الحصاد الآن 💰 (اختياري)")
        print("٦ - إنهاء اليوم والنوم 😴")

        choice = ensure_input("\nاختر (١/٢/٣/٤/٥/٦): ", ["1", "2", "3", "4", "5", "6"])

        if choice == "1":
            energy, seeds, harvest = do_planting(energy, seeds, harvest)
        elif choice == "2":
            energy, feed, harvest, coins = do_poultry(energy, feed, harvest, coins)
        elif choice == "3":
            energy, coins, seeds, feed = do_market(energy, coins, seeds, feed)
        elif choice == "4":
            energy, coins, harvest = do_explore(energy, coins, harvest)
        elif choice == "5":
            harvest, coins = sell_harvest(harvest, coins)
        elif choice == "6":
            line()
            print("🛌 انتهى اليوم… تستعيد نشاطك مع النوم.")
            if random.random() < 0.15:
                print("🌙 مطر خفيف ليلاً… أجواء لطيفة للمزرعة.")
            energy = max_energy
            result = check_end(day, coins, harvest)
            if result == "win":
                line()
                print("🎉 مبروك! أنهيت اليوم الخامس بإنجاز رائع!")
                print(f"النتيجة — 🪙 عملات: {coins} | 🥕 حصاد: {harvest}\n")
                break
            elif result == "lose":
                line()
                print("⌛️ انتهت الأيام الخمسة… لم تحقق الهدف هذه المرة.")
                print(f"النتيجة — 🪙 عملات: {coins} | 🥕 حصاد: {harvest}\n")
                break
            else:
                day += 1
                if day > 5:
                    result = "win" if (coins >= 20 or harvest >= 3) else "lose"
                    print("🎉 مبروك!" if result == "win" else "⌛️ انتهت اللعبة دون تحقيق الهدف.")
                    break

        if energy <= 0:
            print("\n⚠️ نفدت طاقتك اليوم. يجب أن تنام.")
            energy = max_energy
            result = check_end(day, coins, harvest)
            if result is None:
                day += 1
            else:
                line()
                if result == "win":
                    print("🎉 مبروك! أنهيت اليوم الخامس بإنجاز رائع!")
                else:
                    print("⌛️ انتهت الأيام الخمسة… لم تحقق الهدف هذه المرة.")
                print(f"النتيجة — 🪙 عملات: {coins} | 🥕 حصاد: {harvest}\n")
                break

    print("👋 شكرًا للّعب! هل تريد جولة جديدة؟")
    again = ensure_input("🔁 (نعم/لا): ", ["نعم", "لا"])
    if again == "نعم":
        play()
    else:
        print("🌻 إلى لقاء قريب في مزرعتك!")

# تشغيل اللعبة
if __name__ == "__main__":
    play()
