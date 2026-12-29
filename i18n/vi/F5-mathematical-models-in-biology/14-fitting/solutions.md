---
title: Lời giải
source: content/F5-mathematical-models-in-biology/14-fitting/solutions.md
source_hash: "9c7c597b"
translator: agent:f5-ch14
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-14-ready
1. Biến trạng thái thay đổi trong khi mô hình chạy. Tham số là một con số mà mô hình giữ cố định trong một lần chạy.
2. $10\,e^{0.2 \times 5} = 27.2$.
3. $20$ ở 20 đơn vị, và $40 \times 60/80 = 30$ ở 60.
4. $1 + 4 + 1 = 6$.
5. Đạo hàm là $1/x$. Đạo hàm bằng không ở điểm cao nhất và ở điểm thấp nhất.
:::

## Tự kiểm tra

::: answer chk:f5-14-one-gap
A: $36 \times 41.6/51.6 = 29.02$, và phần dư là $26.66 - 29.02 = -2.4$. C: $45 \times 41.6/71.6 = 26.15$, và phần dư là $0.5$.
:::

::: answer chk:f5-14-exact-curve
Không tốt hơn. Có số tham số bằng số điểm thì đường cong bám theo được từng sai số, và chẳng còn gì để thử nó. Hãy yêu cầu nó đoán trước ống thứ tám.
:::

::: answer chk:f5-14-best-slope
$\sum vh = 10.5 + 25.6 = 36.1$ và $\sum h^2 = 0.25 + 0.64 = 0.89$, nên $V_\mathrm{max} = 40.6$. Hai phần dư là $21 - 20.3 = 0.7$ và $32 - 32.4 = -0.4$.
:::

::: answer chk:f5-14-which-tube-shouts
Một sai số nhỏ ở một ống chậm, bị việc lật ngược làm cho lớn lên, hoặc một enzyme không theo quy luật khi có ít đường. Hãy làm lại ống này vài lần, và nhìn cả phần dư trên đường cong thường.
:::

::: answer chk:f5-14-likelihood-ratio
$0.156/0.036 = 4.3$ lần. Không có nghĩa như thế. Bốn và hai không phải là những trung bình duy nhất, và các con số ấy là xác suất của dữ liệu chứ không phải của trung bình.
:::

::: answer chk:f5-14-is-it-in
Độ lệch tăng $6.70 - 2.26 = 4.44$, nhiều hơn 1,73, nên 15 nằm ngoài. $\ln L$ thấp hơn đỉnh $4.44/(2 \times 0.452) = 4.9$.
:::

::: answer chk:f5-14-half-the-range
Bề rộng phải giảm $0.85/0.2 = 4.25$ lần. Việc đó cần số ô gấp $4.25^2 = 18$ lần, khoảng 1 800.
:::

::: answer chk:f5-14-same-ratio
Báo cáo thứ nhất và thứ hai. Cả hai có tỉ số 2, và các ống loãng chỉ cho thấy tỉ số. Báo cáo thứ ba có tỉ số 1,5.
:::

::: answer chk:f5-14-logistic-early
Tốc độ tăng trưởng $r$ được cố định tốt, vì lúc đầu sự tăng trưởng gần như theo hàm mũ. Sức chứa $K$ nằm trong một thung lũng, vì sự đông đúc hầu như chưa lộ ra.
:::

::: answer chk:f5-14-two-stories
Chẳng hạn (0,1; 0,1) và (0,6; 0,6) mỗi năm. Hãy đánh dấu ếch của một năm, rồi đếm xem năm sau còn lại bao nhiêu con có dấu.
:::

::: answer chk:f5-14-level-at-rest
Chỉ có tỉ số $k/g$. Hãy chặn việc tạo ra, rồi xem mức ấy giảm nhanh chừng nào: điều đó cho $g$, rồi cho $k$.
:::

::: answer chk:f5-14-second-look
Mức nước đứng yên chỉ nói rằng nước vào bằng nước ra. Hãy đo dòng vào và thể tích: thể tích chia cho dòng vào là thời gian. Hoặc cho vào hồ một chất màu vô hại rồi xem nó loãng đi nhanh chừng nào.
:::

::: answer chk:f5-14-recall
1. Dữ liệu, một mô hình và một thước đo khoảng cách.
2. Để phần dư lên và phần dư xuống không triệt tiêu nhau. Phần dư lớn cũng bị phạt nặng hơn.
3. Lật ngược một tốc độ thì kéo giãn sai số của các ống chậm, mà những ống này lại đứng ở chỗ chúng kéo mạnh nhất.
4. Dữ liệu được giữ cố định, và các tham số chạy.
5. Khi các sai số độc lập, theo phân phối chuẩn và lớn như nhau.
6. Giữ mọi giá trị có độ lệch cao hơn mức thấp nhất nhiều nhất $3.84\,\sigma^2$.
7. Nhiều cặp tham số khớp tốt gần bằng cặp tốt nhất. Hãy đo ở nơi dự đoán của chúng khác nhau nhiều nhất.
8. Bao nhiêu cũng được: nó đứng yên khi $b = d$. Một quần thể trống cũng đứng yên.
9. Sức chứa của môi trường. Sự tăng trưởng bằng không.
10. Quy luật Poisson. Độ lệch chuẩn là $\sqrt{4} = 2$.
:::

## Bài tập

::: solution exr:f5-14-misfit-by-hand
Các phần là $5/25 = 0.2$, $20/40 = 0.5$ và $60/80 = 0.75$. Nhân với 80 được 16, 40 và 60. Các phần dư là 1, 2 và −2. Độ lệch là $1 + 4 + 4 = 9$. Nó nhỏ hơn 14, nên giữ cặp của D.
:::

::: answer exr:f5-14-misfit-by-hand
Tốc độ 16, 40, 60; phần dư 1, 2, −2; độ lệch 9; giữ cặp của D.
:::

::: solution exr:f5-14-snail
$\sum vh$ trở thành $2.1 \times 1 + 3.9 \times 2 + 6.3 \times 3 = 28.8$, và $\sum h^2$ trở thành $1 + 4 + 9 = 14$. Tốc độ là $28.8/14 = 2.057$. Mô hình cho 2,06, 4,11 và 6,17, nên các phần dư là 0,04, −0,21 và 0,13. Chúng cộng lại bằng −0,04.
:::

::: answer exr:f5-14-snail
2,06 cm mỗi phút; phần dư 0,04, −0,21, 0,13; không, tổng của chúng là −0,04.
:::

::: solution exr:f5-14-read-the-report
Không có khoảng thì người đọc không biết 18,32 đáng giá bao nhiêu. Đơn vị bị thiếu, cách tìm ra các con số cũng vậy. Còn thiếu cả số điểm và những gì đã bị bỏ ra. Câu cuối là sai: những mô hình khác cũng có thể đi sát như thế, nên khớp tốt không cho thấy cơ chế là đúng.
:::

::: answer exr:f5-14-read-the-report
Ba trong số: khoảng, đơn vị, phương pháp, số điểm, những gì bị bỏ ra. Câu sai: "vậy cơ chế là đúng".
:::

::: solution exr:f5-14-second-row
Hai mươi số đếm cộng lại là 94, nên trung bình tốt nhất là $94/20 = 4.7$. Biên cách đó $1.96\sqrt{4.7/20} = 0.95$. Khoảng là 3,75 đến 5,65, và 4,68 nằm bên trong.
:::

::: answer exr:f5-14-second-row
4,7; khoảng 3,75 đến 5,65; có.
:::

::: solution exr:f5-14-how-many-squares
Đặt $1.96\sqrt{5/n} = 0.1$. Khi đó $n = 1.96^2 \times 5/0.1^2 = 1921$. Với 5 tế bào mỗi ô, đó là khoảng 9 600 tế bào.
:::

::: answer exr:f5-14-how-many-squares
Khoảng 1 900 ô và 9 600 tế bào.
:::

::: solution exr:f5-14-seeds
$\ln L = k\ln p + (n-k)\ln(1-p)$. Đạo hàm của nó là $k/p - (n-k)/(1-p)$. Đạo hàm bằng không khi $k(1-p) = (n-k)p$, nên $p = k/n = 0.7$. Độ tụt so với đỉnh là $14\ln(0.5/0.7) + 6\ln(0.5/0.3) = -4.71 + 3.06 = -1.65$ cho 0,5, vậy nó nằm trong. Với 0,4 thì là $14\ln(0.4/0.7) + 6\ln(0.6/0.3) = -7.83 + 4.16 = -3.67$, vậy nó nằm ngoài.
:::

::: answer exr:f5-14-seeds
$p = k/n = 0.7$; 0,5 nằm trong, 0,4 nằm ngoài.
:::

::: solution exr:f5-14-second-series
$\sigma^2 = 17.2/(7-2) = 3.44$. Vạch chắn nằm ở $17.2 + 3.84 \times 3.44 = 30.4$. Độ lệch vượt qua nó giữa 15 và 16, và giữa 20 và 21. Phần dư thường gặp là $\sqrt{3.44} = 1.9$, so với 0,67 ở thí nghiệm 1. Tốc độ gấp đôi mà sai số tăng hơn gấp đôi. Vậy ở đây sai số có thể lớn lên theo tốc độ, và "lớn như nhau" là một giả định cần được thử.
:::

::: answer exr:f5-14-second-series
$\sigma^2 = 3.44$; vạch chắn ở 30,4; khoảng chừng 15,3 đến 20,7; sai số có vẻ lớn lên theo tốc độ.
:::

::: solution exr:f5-14-five-tubes
Một cách chọn tốt là 10, 25, 50, 200 và 500. Hai ống loãng cố định tỉ số, ống 50 thử lại điểm nửa cũ, và hai ống đặc cố định tốc độ cao nhất. Nếu kết quả là 200 thì ống đặc nhất mới đạt $500/700 = 71$ phần trăm tốc độ cao nhất. Khi đó tốc độ cao nhất nằm trong một thung lũng. Hãy thêm ống ở 1 000 và 2 000 rồi khớp lại.
:::

::: answer exr:f5-14-five-tubes
Vài ống thấp hơn 50 nhiều, một ống ở gần đó, vài ống ở nhiều lần 50. Nếu là 200: thêm những ống đặc hơn.
:::

::: solution exr:f5-14-colonies-back
$E = 29.8/20 = 1.49$ và $b - d = \ln(1.49)/4 = 0.100$. Khi đó $b + d = 73 \times 0.100/(20 \times 1.49 \times 0.49) = 0.50$. Một nửa của tổng hai dòng là $b = 0.30$, và $d = 0.20$.
:::

::: answer exr:f5-14-colonies-back
$b = 0.30$ và $d = 0.20$ mỗi ngày.
:::

::: solution exr:f5-14-glow
Ánh sáng là $y = (ck/g)(1 - e^{-gt})$. Nhân đôi $k$ và chia đôi $c$ thì $ck$ giữ nguyên, nên $y$ giữ nguyên ở mọi thời điểm. Chỗ uốn của đường cong cho $g$, rồi độ cao của nó cho $ck$. Hai chữ $c$ và $k$ không xuất hiện ở chỗ nào khác. Đếm số phân tử trong một tế bào, hoặc đo ánh sáng của một phân tử, thì tách được chúng.
:::

::: answer exr:f5-14-glow
Không có gì thay đổi. Nhận dạng được: $g$ và $ck$. Không nhận dạng được: $c$ và $k$. Hãy đo ánh sáng của một số phân tử đã biết.
:::

::: solution exr:f5-14-culture-logs
Các phần dư vào khoảng 10, 100 và 1 000 tế bào. Bình phương của chúng là 100, 10 000 và 1 000 000, nên với E điểm cuối quyết định. Hệ số 1,1 cộng cùng một lượng $\ln 1.1 = 0.095$ vào mỗi logarit. Vậy với F các sai số lớn như nhau, đúng như bình phương tối thiểu giả định. Với tốc độ của enzyme, các sai số bằng nhau *trước khi* lật, và việc lật đã làm hỏng điều đó.
:::

::: answer exr:f5-14-culture-logs
10, 100, 1 000; điểm cuối. Logarit làm những sai số này bằng nhau; một chia cho tốc độ làm những sai số bằng nhau trở nên không bằng nhau.
:::

::: solution exr:f5-14-one-crane-winter
Đàn tăng 5 con với 17 con non, nên 12 con đã mất. Tính trên mỗi con, $b = 17/183 = 0.093$ và $d = 12/183 = 0.066$. Không có màu lông, bạn chỉ biết $b - d = 5/183 = 0.027$.
:::

::: answer exr:f5-14-one-crane-winter
12 con mất; $b = 0.093$, $d = 0.066$; chỉ biết hiệu 0,027.
:::

::: solution exr:f5-14-blocked-gene
Sau khi chặn, $n = 500\,e^{-gt}$. Sau 20 phút còn một nửa, nên $g = \ln 2/20 = 0.035$ mỗi phút. Lúc đứng yên, $k = g\,n = 0.0347 \times 500 = 17$ bản mỗi phút. Điều này giả định rằng việc chặn là trọn vẹn và tức thì, và nó không làm thay đổi sự mất đi.
:::

::: answer exr:f5-14-blocked-gene
$g = 0.035$ mỗi phút, $k$ khoảng 17 mỗi phút; việc chặn có tác dụng ngay và chỉ lên việc tạo ra.
:::

::: hint exr:f5-14-two-tubes
Hãy viết quy luật thành $V_\mathrm{max} = v + K_\mathrm{M}\,v/s$, mỗi ống một lần, rồi cho hai vế phải bằng nhau.
:::

::: answer exr:f5-14-two-tubes
1. $v_1 + K_\mathrm{M}v_1/s_1 = v_2 + K_\mathrm{M}v_2/s_2$ cho công thức.
2. Điểm nửa là 23,5, rồi 53, rồi 117.
3. Khi $v_1/s_1 \le v_2/s_2$. Khi đó tốc độ tăng ít nhất là tỉ lệ với lượng đường, và hai điểm không cho thấy chỗ uốn nào.
:::

::: hint exr:f5-14-pool
Hãy cho đạo hàm của $\sum (K_i - K)^2/e_i^2$ bằng không, với $e_i$ là sai số chuẩn. Khi đó tổng các trọng số $1/e_i^2$ cho $1/e^2$ của kết quả.
:::

::: answer exr:f5-14-pool
$K = \sum (K_i/e_i^2)\big/\sum (1/e_i^2) = 18.0$. Các trọng số là 1, 0,55 và 0,09, nên $e = 1/\sqrt{1.64} = 0.78$. Thí nghiệm 1 quyết định, và thí nghiệm 4 hầu như không tính tới.
:::
