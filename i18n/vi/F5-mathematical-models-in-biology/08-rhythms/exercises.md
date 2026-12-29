---
title: Bài tập
source: content/F5-mathematical-models-in-biology/08-rhythms/exercises.md
source_hash: "f3b82d82"
translator: agent:f5-ch08
reviewed_by: ""
---

Trước khi tính, hãy nói bằng lời bạn chờ đợi sự đứng yên, một dao động tắt dần, hay một dao động còn mãi.

::: exercise exr:f5-08-two-steps-late {level=1 kind=computation}
Lấy quy tắc của @sec:a-shower-that-answers-late với dòng nước đến trễ hai bước. Lúc đầu độ lệch là $-8$.

1. Điền các độ lệch cho các bước từ 1 đến 8.
2. Nước vượt quá 38 °C bao nhiêu, và dao động có vẻ lớn lên không?
:::

::: exercise exr:f5-08-three-brakes {level=1 kind=computation}
Dùng @eq:f5-08-late-logistic cho ba quần thể bịa ra. Voi: $r = 0.06$ mỗi năm, độ trễ 10 năm. Chuột đồng: $r = 0.02$ mỗi ngày, độ trễ 60 ngày. Mọt: $r = 0.3$ mỗi ngày, độ trễ 7 ngày.

1. Tìm $r\tau$ của từng quần thể.
2. Quần thể nào dao động mãi, và với chu kì ít nhất khoảng bao nhiêu?
:::

::: exercise exr:f5-08-one-more-crowd {level=1 kind=computation}
Một cái lồng đã có 1 020 con ruồi suốt hơn hai tuần. Dùng @eq:f5-08-blowfly với các con số của mục ấy. Mỗi ngày có bao nhiêu con trưởng thành mới ra, bao nhiêu con chết, và số ruồi có đang tăng không?
:::

::: exercise exr:f5-08-count-the-gaps {level=1 kind=data}
Các đỉnh đếm được của đàn ruồi nằm ở ngày 26, 66, 96, 144, 188, 220, 254, 288 và 334.

1. Tìm khoảng cách trung bình của bốn đỉnh đầu và của bốn đỉnh cuối.
2. Một người bạn lấy khoảng ngắn nhất và khoảng dài nhất làm sai số của số trung bình. Vì sao như thế là quá nhiều?
:::

::: exercise exr:f5-08-name-the-swing {level=1 kind=context}
Dòng nào của bảng trong @sec:a-loop-that-draws-itself hợp nhất? (a) Một cái xích đu trong công viên không ai đẩy. (b) Độ ấm của một hòn đá qua ngày và đêm. (c) Một trái tim đập nhanh sau khi giật mình và mười phút sau lại như cũ. Hãy nói bạn sẽ làm gì để thử từng câu trả lời.
:::

::: exercise exr:f5-08-back-in-two-days {level=2 kind=computation}
Trong @eq:f5-08-clock-rule cho $r = 1.5$ mỗi ngày. Nghiệm của quy tắc logistic cho $\frac{A}{A_0} = \frac{1}{1 + c\, e^{-rt}}$, trong đó $c = \frac{A_0}{A(0)} - 1$.

1. Một dao động bắt đầu ở một nửa độ lớn, một dao động khác ở gấp đôi độ lớn. Tìm cả hai sau hai ngày.
2. Dao động cần bao lâu để đi từ một phần mười đến chín phần mười độ lớn?
:::

::: exercise exr:f5-08-twice-the-liver {level=2 kind=derivation}
Cho cái lồng gấp đôi lượng gan, và giả sử điều này làm $N_\mathrm{m}$ tăng gấp đôi và không đổi gì khác.

1. Thay $N = N_\mathrm{m} u$ vào @eq:f5-08-blowfly và chỉ ra rằng $N_\mathrm{m}$ biến mất khỏi phương trình của $u$.
2. Điều này nói gì về con số đứng yên, độ lớn của dao động và chu kì của nó?
3. Một người nuôi ruồi muốn bớt dao động nên mua thêm gan. Hãy nhận xét.
:::

::: exercise exr:f5-08-how-steep {level=2 kind=derivation}
Trong vòng ba protein, $s = n q/(1+q)$ với $q = p^{*n}$.

1. Chỉ ra rằng $s < n$, và nói vì sao $n = 2$ không bao giờ dao động được.
2. Ở ranh giới $s = 2$. Tìm $q$, $p^*$ và $\alpha$ ở đó cho $n = 3$ và cho $n = 4$.
3. Vòng nào cần tạo ra ít protein hơn để dao động? Hãy nói bằng lời.
:::

::: exercise exr:f5-08-dying-flies {level=2 kind=data}
Từ ngày 0 đến ngày 18 các số đếm là 948, 942, 911, 858, 801, 676, 504, 397, 248 và 146.

1. Nếu không có con mới nào ra, số ruồi giảm theo $e^{-gt}$. Tìm $g$ từ ngày 0 đến ngày 18, và từ ngày 10 đến ngày 18.
2. So với giá trị khớp 0,161 mỗi ngày. Nêu hai lí do khiến hai đoạn khác nhau.
:::

::: exercise exr:f5-08-ring-in-minutes {level=2 kind=estimation}
Một protein ức chế có thời gian bán huỷ 10 phút trong tế bào.

1. Tìm tuổi thọ trung bình của nó. (Đó là thời gian bán huỷ chia cho $\ln 2$.)
2. Ước tính chu kì của một vòng có $n = 3$ và $\alpha = 20$.
3. Vòng đầu tiên có chu kì 160 phút. Nêu hai bước mà mô hình bỏ qua và làm vòng chậm hơn.
:::

::: exercise exr:f5-08-embryo-delay {level=2 kind=estimation}
Một gene bị chính protein của nó làm dừng, và nhịp trong phôi cá ngựa vằn có chu kì 30 phút.

1. Ước tính độ trễ, một lần với bốn độ trễ trong một vòng và một lần với 2,7.
2. Liệt kê những gì phải xảy ra trong thời gian ấy, từ lúc đọc gene đến lúc gene dừng.
3. Một phôi được giữ mát hơn. Bạn chờ đợi chu kì ra sao, và điều đó khác đồng hồ trong ống thế nào?
:::

::: exercise exr:f5-08-lake-test {level=2 kind=context}
Trong một cái hồ, rận nước có hai đỉnh mỗi năm. Một người nói: do mùa xuân và mùa thu. Người khác nói: rận nước ăn tảo, và cái phanh đến trễ.

1. Mỗi ý báo trước điều gì cho các bể có ánh sáng và độ ấm không đổi?
2. Lập kế hoạch cho phép thử: bao nhiêu bể, đếm gì và trong bao lâu, đối chứng là gì?
3. Kết quả nào sẽ bác bỏ ý thứ hai?
:::

::: exercise exr:f5-08-without-a-swing {level=3 kind=derivation}
Hãy tìm một đường giảm không có dao động trong $\frac{dx}{dt} = -r\, x(t-\tau)$: thay $x = e^{-mt}$ với $m > 0$.

1. Chỉ ra rằng $m\tau\, e^{-m\tau} = r\tau$.
2. Tìm giá trị lớn nhất của $u e^{-u}$ khi $u > 0$.
3. Với $r\tau$ nào thì có đường giảm như thế? Đặt 0,3 và 1,0 của @fig:f5-08-late-brake vào đúng chỗ.
:::

::: exercise exr:f5-08-border-of-the-cage {level=3 kind=derivation}
Ở gần con số đứng yên, mô hình đàn ruồi trở thành $\frac{dx}{dt} = -g\, x(t) - b\, x(t-\tau)$, với $b = g\left(\ln \frac{P}{g} - 1\right)$.

1. Dẫn ra điều này. (Đạo hàm của $N e^{-N/N_\mathrm{m}}$ là $(1 - N/N_\mathrm{m})\, e^{-N/N_\mathrm{m}}$.)
2. Thay $x = A \cos \omega t$ và chỉ ra rằng $\cos \omega\tau = -g/b$ và $\omega = b \sin \omega\tau$.
3. Tìm độ trễ ở ranh giới cho các con số của cái lồng. So với 14 ngày.
4. Chỉ ra rằng khi $P/g$ nhỏ hơn $e^2$ thì không có ranh giới như vậy.
:::

::: exercise exr:f5-08-longer-rings {level=3 kind=derivation}
Một vòng có một số lẻ $m$ protein ức chế, tất cả đều giống nhau.

1. Từ một protein sang protein kế tiếp trong vòng, sóng quay đi nửa vòng và thêm một góc $\pi/m$. Vì sao $m$ lần quay ấy phải cộng lại thành những vòng trọn?
2. Chỉ ra rằng dao động lớn lên nếu $s > 1/\cos\frac{\pi}{m}$. Kiểm tra với $m = 3$.
3. Tìm ranh giới cho $m = 5$. Vòng dài hơn có cần cái phanh dốc hơn không?
:::

::: exercise exr:f5-08-run-it {level=3 kind=computation}
Hãy viết một lần chạy của @eq:f5-08-late-logistic trong bảng tính. Lấy $K = 1$ và $\tau = 1$, với bước thời gian $0.05$. Ô của con số kế tiếp là con số này cộng bước nhân với tốc độ, còn cái phanh đọc ô nằm cao hơn 20 hàng.

1. Bắt đầu từ 0,1 với $r = 1.0$ và tìm đỉnh đầu tiên.
2. Lấy $r = 1.8$ và tìm chu kì khi dao động đã đều.
3. Giảm bước còn một nửa. Những chữ số nào thay đổi?
:::
