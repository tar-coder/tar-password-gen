# import random
import string

print("=== TAR-CODER PASSWORD GENERATOR ===")

# ဘယ်နှစ်လုံးပါတဲ့ Password လိုချင်လဲ မေးမယ်
length = int(input("Password အရှည် ဘယ်နှစ်လုံး လိုချင်လဲ (ဥပမာ- 12): "))

# အင်္ဂလိပ်စာလုံး အကြီး၊ အသေး၊ ဂဏန်း နဲ့ သင်္ကေတတွေ ပေါင်းထည့်မယ်
characters = string.ascii_letters + string.digits + "!@#$%^&*"

# ကျပန်း (Random) ရွေးထုတ်ပြီး Password ဖန်တီးမယ်
password = "".join(random.choice(characters) for i in range(length))

print(f"\nသင့်အတွက် Password အသစ်: {password}")
