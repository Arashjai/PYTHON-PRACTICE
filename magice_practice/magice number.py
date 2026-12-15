
from fa_print import fa_print# برای تایپ شکل درست فارسی فراخوانی تابع فارسی
number_in=int(input())# دریافت ورودی کاربر
if  (number_in % 3 == 0) and  (number_in % 5 == 0):
    fa_print(f'the {number_in} is "افسانه ایی"')
elif number_in % 5 == 0 :
    fa_print(f'the {number_in} is "نفرین شده"')
elif number_in % 3 == 0 :
    fa_print(f'the {number_in} is "جادویی" ')
else:
    fa_print(f'the {number_in} is "معمولی"')
    