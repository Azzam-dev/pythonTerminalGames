# Game: Date Seller (Arabic UI, English identifiers only)
import random

DAYS = 3
BASE_COST_PER_KG = 12       # تكلفة الجملة للكجم (ثابت داخلي لا يظهر كعنصر)
SWEET_PRICE = 25            # سعر مناسب للسوق (لتقدير الإقبال)
MIN_PROB, MAX_PROB = 0.05, 0.95

def line():
    print("\n" + "-" * 60)

def clamp(x, lo, hi):
    return max(lo, min(hi, x))

def demand_prob(price_per_kg):
    """
    احتمال شراء الزبون الواحد اعتمادًا على السعر:
    عند 25 ريال ≈ 0.60
    كل 1 ريال فوق/تحت يغيّر الاحتمال بنحو 0.04
    """
    delta = price_per_kg - SWEET_PRICE
    p = 0.60 - 0.04 * delta
    return clamp(p, MIN_PROB, MAX_PROB)

def ensure_price(prompt_text):
    while True:
        s = input(prompt_text).strip()
        try:
            v = float(s)
            if v <= 0:
                print("❌ أدخل سعرًا أكبر من صفر.")
                continue
            return round(v, 2)
        except ValueError:
            print("❌ أدخل رقمًا صحيحًا/عشريًا.")

def play():
    stock_kg = 80          # المخزون الابتدائي (كجم)
    cash = 0.0             # الربح الصافي (إيراد - تكلفة)
    day = 1

    print("\n" + "=" * 60)
    print("🧺 لعبة: بياع تمر — هدفك خلال ٣ أيام تربح ٥٠٠ ريال صافي")
    print("العناصر: 🌾 المخزون | 💵 النقود | 🏷️ السعر | 👥 الزوار")
    print("=" * 60)

    while day <= DAYS:
        # تحديد الزوار والسعر
        visitors_today = random.randint(10, 30)
        line()
        print(f"📅 اليوم {day}/{DAYS}")
        print(f"🌾 المخزون: {stock_kg:.0f} كجم | 💵 النقود: {cash:.2f} ر.س | 👥 الزوار المتوقعون: {visitors_today}")
        price_per_kg = ensure_price("🏷️ حدّد سعر البيع للكجم (ريال): ")

        # محاكاة اليوم
        prob = demand_prob(price_per_kg)
        sold_kg_today = 0
        revenue_today = 0.0
        buyers = 0

        for _ in range(visitors_today):
            if stock_kg <= 0:
                break
            if random.random() <= prob:
                qty = random.randint(1, 3)
                qty = min(qty, stock_kg)   # لا نبيع أكثر من المتوفر
                stock_kg -= qty
                sold_kg_today += qty
                buyers += 1
                revenue_today += qty * price_per_kg

        # الربح الصافي لليوم (إيراد - تكلفة جملة)
        cost_today = sold_kg_today * BASE_COST_PER_KG
        profit_today = revenue_today - cost_today
        cash += profit_today

        # تقرير اليوم
        line()
        print("🧾 تقرير اليوم:")
        print(f"👥 الزوار: {visitors_today} | 🛍️ المشترون: {buyers}")
        print(f"📦 المبيع: {sold_kg_today} كجم")
        print(f"💳 الإيراد: {revenue_today:.2f} ر.س")
        print(f"🏭 التكلفة: {cost_today:.2f} ر.س")
        print(f"💵 الربح اليومي: {profit_today:.2f} ر.س")
        print(f"🌾 المخزون المتبقي: {stock_kg:.0f} كجم")
        day += 1

        if day <= DAYS and stock_kg <= 0:
            print("⚠️ نفد المخزون! ستكمل الأيام المتبقية بدون مبيعات.")
        if day <= DAYS:
            input("⏭️ اضغط Enter للانتقال لليوم التالي...")

    # النتيجة النهائية
    line()
    print("🏁 نهاية اليوم الثالث")
    print(f"💵 إجمالي الربح الصافي: {cash:.2f} ر.س")
    if cash >= 500:
        print("🎉 مبروك! حقّقت الهدف ووصلت ٥٠٠ ريال أو أكثر.")
    else:
        print("⌛ لم تصل إلى ٥٠٠ هذه المرة. جرّب تسعيرًا مختلفًا غدًا!")

    # إعادة لعب
    line()
    again = input("🔁 جولة جديدة؟ (نعم/لا): ").strip()
    if again == "نعم":
        play()
    else:
        print("👋 شكرًا للّعب!")

if __name__ == "__main__":
    play()