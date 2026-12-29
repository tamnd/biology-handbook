---
title: Bài tập
source: content/B1-microbiology/06-how-microbes-grow/exercises.md
source_hash: "2994e485"
translator: agent:b1-ch06
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ.

::: exercise exr:b1-06-name-the-part {level=1 kind=context}
Hãy gọi tên phần của đường cong sinh trưởng mà mỗi mẻ cấy đang ở đó.

1. Số lượng đã giữ nguyên trong một ngày, và nước canh mới làm các tế bào bắt đầu lại.
2. Số lượng bằng lúc đầu, và các tế bào làm ra nhiều ribosome.
3. Số lượng lớn gấp tám lần so với một giờ rưỡi trước, và một giờ rưỡi trước đó nữa nó lại nhỏ hơn tám lần.
4. Độ đục bằng tuần trước, nhưng cứ hai mươi tế bào chỉ một tế bào còn phân chia được.
:::

::: exercise exr:b1-06-five-doublings {level=1 kind=computation}
Một mẻ cấy có 150 000 tế bào trong một mililit lúc chín giờ và 4 800 000 lúc một giờ chiều. (Số đặt ra.)

1. Đó là bao nhiêu lần nhân đôi?
2. Thời gian nhân đôi là bao nhiêu phút?
3. Tốc độ sinh trưởng mỗi giờ là bao nhiêu?
:::

::: exercise exr:b1-06-read-the-hills {level=1 kind=data}
Hãy dùng @fig:b1-06-cold-warm-hot.

1. Loài nào trong bốn loài mọc ở \qty{5}{°C}?
2. Những loài nào mọc ở \qty{45}{°C}?
3. Ở nhiệt độ nào giữa 0 và 125 độ thì không loài nào trong bốn loài cho thấy sinh trưởng?
4. Ở \qty{14}{°C}, *Colwellia* ở mức 100 phần trăm, còn *E. coli* ở mức khoảng 8 phần trăm. Từ hình, bạn có nói được loài nào trong hai loài nhân đôi nhanh hơn ở \qty{14}{°C} không? Bạn còn cần gì nữa?
:::

::: exercise exr:b1-06-two-runs {level=2 kind=data}
Các số đo này lấy từ hai lần chạy của bộ dữ liệu `ecoli-warmth` [@gonzalezsiso2026data]. Mỗi số là trung vị của tám giếng, đã trừ mẫu trắng.

| Lần chạy | Thời điểm đầu (phút) | Mật độ quang | Thời điểm sau (phút) | Mật độ quang |
| --- | --- | --- | --- | --- |
| \qty{31}{°C} | 114,7 | 0,078 | 174,7 | 0,156 |
| \qty{45}{°C} | 29,5 | 0,042 | 84,5 | 0,158 |

1. Hãy tính cả hai thời gian nhân đôi.
2. Sau 24 giờ, lần chạy thứ nhất ở mức 0,737 và lần thứ hai ở mức 0,325. Lần nào cho sản lượng lớn hơn, và gấp bao nhiêu lần?
3. Một người bạn kết luận: "Nhiệt làm các tế bào lười đi." Hãy viết một câu tốt hơn.
:::

::: exercise exr:b1-06-time-that-is-left {level=3 kind=derivation}
Một mẻ cấy bắt đầu với ít tế bào và nhân đôi trong thời gian $T_\mathrm{d}$. Lượng thức ăn đã bị ăn tỉ lệ thuận với số tế bào $N$, vì các tế bào ban đầu quá ít nên không cần tính. Thức ăn hết khi số lượng là $N_\mathrm{end}$. Ở thời điểm này mẻ cấy đã ăn hết phần $f$ của thức ăn.

1. Hãy chứng tỏ rằng thời gian còn lại là $T_\mathrm{d}\,\log_2(1/f)$.
2. Hãy tính nó cho $f$ = 1/2, 1/4 và 1/1000, theo đơn vị là thời gian nhân đôi.
3. Công thức coi tốc độ là không đổi cho đến cuối. Hãy dùng @ev:b1-06-old-and-new để nói sai số lớn bao nhiêu trong một mẻ cấy kiểu ấy.
:::

::: exercise exr:b1-06-nine-runs {level=3 kind=data}
Hãy lấy tệp `readings.csv` của bộ dữ liệu `ecoli-warmth` từ trang web của chương này. Nó có chín lần chạy, mỗi lần tám giếng.

1. Với mỗi lần chạy, lấy trung vị của tám giếng và trừ đi 0,084, số đo của một giếng không có tế bào.
2. Với mỗi lần chạy, tìm khoảng một giờ mà logarit tăng nhiều nhất, và tính thời gian nhân đôi từ đó.
3. Vẽ thời gian nhân đôi và số đo cuối cùng theo nhiệt độ được ghi.
4. Lần chạy có mức đặt 35 lại có nhiệt độ được ghi là 37. Bạn làm gì với nó, và vì sao bạn phải nói điều đó trong báo cáo?
5. Mỗi lần chạy là một tấm nhựa. Bạn có thể khẳng định những điều gì, và với điều nào bạn cần thêm tấm nhựa?
:::
