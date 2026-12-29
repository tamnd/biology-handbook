---
title: Bài tập
source: content/M1-proteins-and-enzymes/11-measuring-speed/exercises.md
source_hash: "7a57edcc"
translator: agent:m1-ch11
reviewed_by: ""
---

Định luật là @eq:m1-11-rate-law. Với các tốc độ ban đầu của năm 1913, hãy dùng 55 độ cho một mol sucrose trong một lít.

::: exercise exr:m1-11-first-rates {level=1 kind=data}
Trong lần chạy thứ nhất của năm 1913, bình chứa \qty{333}{mmol/L} sucrose. Số đọc sẽ giảm 18,57 độ nếu toàn bộ bị cắt [@michaelis1913].

| Thời gian, phút | 0 | 7 | 26 | 117 |
| --- | --- | --- | --- | --- |
| Độ giảm, tính bằng độ | 0 | 0,305 | 0,980 | 3,968 |

1. Tính tốc độ trung bình từ lúc đầu tới mỗi thời điểm trong ba thời điểm sau.
2. Ở mỗi thời điểm, bao nhiêu phần trăm đường đã bị cắt?
3. Bài báo cho tốc độ ban đầu 0,0364. Số nào trong ba số của bạn gần nhất, và vì sao số đầu tiên không phải là tốt nhất?
:::

::: exercise exr:m1-11-shares {level=1 kind=computation}
Một enzyme bịa ra có $V_\mathrm{max}$ là \qty{90}{µmol/L} trong một giây và $K_\mathrm{M}$ là \qty{40}{µmol/L}. Tính tốc độ ban đầu ở 4, 40, 120 và \qty{360}{µmol/L} cơ chất.
:::

::: exercise exr:m1-11-two-curves {level=1 kind=context}
Hai đường cong đều cong lại. Một đường cho sản phẩm theo thời gian, đường kia cho tốc độ ban đầu theo cơ chất. Với mỗi đường, hãy nói vì sao nó cong lại, và bạn sẽ thêm gì vào bình để đường thứ nhất lại đi lên.
:::

::: exercise exr:m1-11-which-constant {level=1 kind=context}
Với mỗi thay đổi, hãy nói điều gì xảy ra với $V_\mathrm{max}$, với $K_\mathrm{M}$ và với $k_\mathrm{cat}$: tăng, giảm, như cũ, hay không nói được.

1. Bạn dùng một phần ba lượng enzyme.
2. Bạn tăng cơ chất gấp đôi.
3. Một mạch bên bị thay, và chỉ bước phản ứng $k_2$ chậm đi mười lần. Ở enzyme này $k_2$ vốn đã nhỏ hơn $k_{-1}$ rất nhiều.
4. Bạn cho enzyme một cơ chất khác.
:::

::: exercise exr:m1-11-rounds {level=1 kind=computation}
Một dung dịch chứa \qty{5}{mg} một enzyme bịa ra trong một lít. Enzyme có khối lượng mol \qty{50000}{g/mol} và một trung tâm hoạt động. Khi cơ chất dồi dào, nó làm ra \qty{40}{µmol/L} sản phẩm trong một giây. Tìm nồng độ các trung tâm hoạt động, hằng số xúc tác và thời gian cho một vòng.
:::

::: exercise exr:m1-11-experiment-one {level=2 kind=data}
Ba bình của thí nghiệm thứ nhất năm 1913 [@michaelis1913]:

| Sucrose, mmol/L | 5,2 | 20,8 | 333 |
| --- | --- | --- | --- |
| Tốc độ ban đầu, độ mỗi phút | 0,00866 | 0,02114 | 0,03636 |

Phép khớp trực tiếp cho cả bảy bình của thí nghiệm này cho $V_\mathrm{max}$ = 0,0391 và $K_\mathrm{M}$ = \qty{17.9}{mmol/L}.

1. Tính tốc độ theo định luật cho mỗi bình trong ba bình.
2. Mỗi tốc độ đo được lệch bao nhiêu phần trăm?
3. Theo định luật, tốc độ sẽ tăng bao nhiêu nếu bạn đi từ 333 lên \qty{3330}{mmol/L}? Vì sao bạn sẽ không thử?
:::

::: exercise exr:m1-11-sensor {level=2 kind=context}
Lấy glucokinase có $K_\mathrm{M}$ là \qty{8}{mmol/L}, và một dạng bịa ra có $K_\mathrm{M}$ là \qty{4}{mmol/L} với cùng tốc độ cực đại.

1. Ở \qty{5}{mmol/L} glucose, mỗi dạng đạt phần nào của tốc độ cực đại?
2. Một tế bào tuyến tuỵ tiết insulin khi glucokinase của nó vượt một tốc độ nào đó. Ở mức glucose nào dạng mới đạt tốc độ mà dạng bình thường có ở 5?
3. Hãy dự đoán điều này làm gì với đường trong máu.
:::

::: exercise exr:m1-11-competing {level=2 kind=computation}
Một enzyme bịa ra nhận hai cơ chất. Với A, $k_\mathrm{cat}$ là 100 mỗi giây và $K_\mathrm{M}$ là \qty{1}{mmol/L}. Với B, chúng là 10 mỗi giây và \qty{0.01}{mmol/L}.

1. Tính cả hai hiệu suất.
2. Mỗi cơ chất ở trong một bình riêng, với \qty{100}{mmol/L}. Cơ chất nào được dùng nhanh hơn?
3. Cả hai ở trong một bình với cùng nồng độ. Khi đó tỉ số của hai tốc độ là tỉ số của hai hiệu suất. Bây giờ cơ chất nào được dùng nhanh hơn, và nhanh hơn mấy lần?
4. Làm sao câu trả lời cho 2 và 3 lại khác nhau được?
:::

::: exercise exr:m1-11-plan-a-table {level=2 kind=context}
Bạn phải đo $K_\mathrm{M}$ của một enzyme. Một bài báo cũ nói "khoảng \qty{0.5}{mmol/L}". Bạn có đủ enzyme cho 24 bình.

1. Hãy chọn các nồng độ cơ chất và số bình cho mỗi nồng độ.
2. Làm sao bạn biết mình được đo trong bao lâu?
3. Nêu hai đối chứng, và nói mỗi cái loại trừ điều gì.
4. Bạn chạy các bình theo thứ tự nào?
:::

::: exercise exr:m1-11-empty-pool {level=2 kind=estimation}
Một vi khuẩn có thể tích khoảng \qty{1}{µm^3}, tức $10^{-15}$ lít. Một cơ chất bậc trung ở \qty{0.1}{mmol/L}, và một enzyme bậc trung có hằng số xúc tác 10 mỗi giây. Giả sử tế bào chứa 1 000 phân tử enzyme này, tất cả đều bận.

1. Trong tế bào có bao nhiêu phân tử cơ chất?
2. Nếu không có phân tử mới nào được làm ra, chúng sẽ hết sau bao nhiêu giây?
3. Điều này cho bạn biết gì về các chất trong tế bào?
:::

::: exercise exr:m1-11-rubisco-swap {level=2 kind=context}
"Rubisco của một vi khuẩn lam nọ làm 14 vòng trong một giây, của rau chân vịt chỉ 3. Hãy đưa cái nhanh vào rau chân vịt, và cây sẽ lớn nhanh hơn bốn lần." Hãy đánh giá lời khẳng định này.

1. Dùng $K_\mathrm{M}$ = 12 và \qty{170}{µmol/L} carbon dioxide, và bỏ qua oxygen. Ở nồng độ carbon dioxide nào hai enzyme chạy nhanh bằng nhau?
2. Trong tế bào lá chưa có tới mười. Từ đó suy ra gì?
3. Bạn còn phải cho cây thêm gì nữa?
:::

::: exercise exr:m1-11-product-grips {level=3 kind=data}
Khi một sản phẩm ngồi vào chỗ của cơ chất, tốc độ ban đầu là $v = V_\mathrm{max}[\text{S}]/(K_\mathrm{M}(1 + P/K_\mathrm{P}) + [\text{S}])$. Ở đây $P$ là nồng độ của sản phẩm và $K_\mathrm{P}$ là hằng số phân li của nó.

Trong các bình của @ev:m1-11-products-in-the-way, sucrose và đường thêm vào đều ở \qty{83.3}{mmol/L}, và $K_\mathrm{M}$ là 16,7. Tốc độ ban đầu khi không thêm đường gấp 1,18 lần tốc độ khi có glucose và gấp 1,26 lần tốc độ khi có fructose [@michaelis1913].

1. Tìm $K_\mathrm{P}$ cho glucose và cho fructose.
2. Enzyme giữ chất nào trong hai chất chặt hơn?
3. Từ nhiều phép thử hơn, bài báo cho 89 và \qty{58}{mmol/L}. Các giá trị của bạn khác thế. Tỉ số 1,18 phải thay đổi bao nhiêu để đưa bạn tới 89?
:::

::: exercise exr:m1-11-whole-course {level=3 kind=derivation}
Định luật đúng ở mỗi thời điểm của một lần chạy, chừng nào sản phẩm không làm phiền. Khi đó cơ chất $s$ giảm với tốc độ $V_\mathrm{max}s/(K_\mathrm{M} + s)$.

1. Chứng tỏ rằng thời gian để cơ chất giảm từ $s_0$ xuống $s$ là $t = \left(s_0 - s + K_\mathrm{M}\ln(s_0/s)\right)/V_\mathrm{max}$.
2. Enzyme bịa ra của @fig:m1-11-flat-complex có $V_\mathrm{max}$ = \qty{5}{µmol/L} trong một giây và $K_\mathrm{M}$ = \qty{20}{µmol/L}. Dùng hết một nửa của \qty{100}{µmol/L} mất bao lâu? Một phần tư tiếp theo mất bao lâu?
3. Công thức trở thành gì khi $s_0$ lớn hơn $K_\mathrm{M}$ rất nhiều, và thành gì khi nó nhỏ hơn rất nhiều?
:::

::: exercise exr:m1-11-tied-constants {level=3 kind=derivation}
Bây giờ cho bước cuối cũng chạy ngược, với hằng số tốc độ $k_{-2}$: enzyme và sản phẩm tạo thành phức chất.

1. Ở cân bằng, mỗi bước chạy xuôi nhanh bằng chạy ngược. Hãy viết điều này cho cả hai bước.
2. Chứng tỏ rằng hằng số cân bằng $[\text{P}]/[\text{S}]$ là $k_1 k_2/(k_{-1}k_{-2})$.
3. Một đột biến làm $k_2$ nhỏ đi mười lần. Điều gì phải xảy ra với ba hằng số còn lại khi gộp chung? Đây là quy tắc nào của Chương 10, Enzyme tăng tốc phản ứng như thế nào?
:::

::: exercise exr:m1-11-water-test {level=3 kind=context}
Một bài báo nói rằng một enzyme bịa ra "bị giới hạn bởi khuếch tán", vì hiệu suất của nó là $2 \times 10^{8}$ lít mỗi mol trong một giây.

1. Vì sao con số ấy chưa đủ?
2. Hãy lập kế hoạch cho phép thử với nước đặc hơn. Nói bạn sẽ đo gì, ở những nồng độ cơ chất nào, và với hai đối chứng nào.
3. Hãy vẽ kết quả mà bạn chờ đợi nếu bài báo đúng, và kết quả nếu nó sai.
4. Hiệu suất giảm còn 0,7 khi dung dịch đặc gấp đôi. Bạn kết luận gì?
:::
