---
title: Bớt đánh cá, thêm cá mập
source: content/F5-mathematical-models-in-biology/09-two-species/04-less-fishing-more-sharks.md
source_hash: "17b9c971"
translator: agent:f5-ch09
reviewed_by: ""
---

Hãy trở lại bến cảng. Tấm lưới không hỏi ai ăn ai. Nó kéo lên cá mòi và cá mập cùng một lúc. Khi chiến tranh giữ thuyền trong cảng, cả hai đều được yên. Bây giờ mô hình phải nói ai được lợi từ đó.

## Các trung bình không phụ thuộc vào vòng

Các con số lên rồi xuống, nên hãy hỏi trung bình của một vòng trọn vẹn. Một mẹo ngắn cho ra nó.

::: derivation der:f5-09-averages (Trung bình trong một vòng)
Chia @eq:f5-09-prey cho $x$ và dùng @eq:f5-09-log. Mức tăng trên mỗi con là
$$ \frac{d}{dt} \ln x = a - b y. $$
Cộng dồn điều này trong một vòng dài $T$. Ở vế trái bạn được $\ln x$ lúc cuối trừ $\ln x$ lúc đầu. Lượt chạy đã về chỗ bắt đầu, nên hiệu đó bằng không. Ở vế phải bạn được $aT$ trừ $b$ lần tổng của $y$ trong cả vòng. Do đó
$$ 0 = aT - b \int_0^T y \, dt, \qquad \text{nên trung bình của } y = \frac{1}{T} \int_0^T y \, dt = \frac{a}{b}. $$ {#eq:f5-09-mean}
Cũng các bước ấy với @eq:f5-09-hunter cho trung bình của $x$ là $c/d$.
:::

Vậy các trung bình chính là các con số đứng yên, trên vòng nhỏ cũng như trên vòng lớn. Lượt chạy từ 100 thỏ của ta có các trung bình 50,0 và 20,0. Lượt chạy từ 150 thỏ cũng thế.

## Bây giờ thả lưới vào

Giả sử mỗi năm thuyền lấy đi một phần $f$ của con mồi và cùng phần $f$ ấy của kẻ săn mồi. Khi đó mỗi loại có thêm một khoản mất tính trên mỗi con:

$$ \frac{dx}{dt} = (a - f) x - b x y, \qquad \frac{dy}{dt} = d x y - (c + f) y. $$ {#eq:f5-09-fishing}

Đây là các phương trình cũ với những con số khác: $a$ đã thành $a - f$, và $c$ đã thành $c + f$. Vậy mọi điều ta biết vẫn đúng, miễn là $f$ nhỏ hơn $a$. Các trung bình bây giờ là

$$ \bar{x} = \frac{c + f}{d}, \qquad \bar{y} = \frac{a - f}{b}. $$ {#eq:f5-09-fished-means}

Hãy đọc các dấu. Đánh cá nâng trung bình của con mồi và hạ trung bình của kẻ săn mồi. Sự yên ổn làm ngược lại: ít con mồi hơn và nhiều kẻ săn mồi hơn. Volterra tìm ra điều này và gọi nó là một định luật [@volterra1926].

::: example ex:f5-09-war (Một vùng biển bịa ra)
Lấy $a$ là 1,0 và $c$ là 0,5 mỗi năm, $b$ là 0,2 và $d$ là 0,05, với lượng cá tính bằng tấn trên mỗi kilômét vuông. Khi $f$ bằng 0,3 mỗi năm, các trung bình là $0.8/0.05 = 16$ cho con mồi và $0.7/0.2 = 3.5$ cho kẻ săn mồi. Kẻ săn mồi chiếm $3.5/19.5 = 0.18$ của toàn bộ số cá.

Trong chiến tranh $f$ giảm còn 0,1. Các trung bình thành $0.6/0.05 = 12$ và $0.9/0.2 = 4.5$. Kẻ săn mồi bây giờ chiếm $4.5/16.5 = 0.27$ của toàn bộ số cá. Nếu thuyền lấy cùng một phần của cả hai loại, chợ cũng cho thấy điều này: 18 phần trăm trước và 27 phần trăm sau.
:::

::: simulation sim:f5-09-predprey (Kẻ săn đi sau con mồi) {sim=predprey}
Chương trình `predprey` giải các phương trình Lotka và Volterra. Mọi con số đều tự đặt ra. Ở trạng thái nghỉ có 500 con mồi và 50 kẻ săn, còn lúc đầu có 1 000 con mồi và 50 kẻ săn. Chương trình ghi hai số ấy theo thời gian vào `sims/F5/predprey/out/`. Một vòng mất 9,23 năm. Con mồi đi từ 203 đến 1 000, kẻ săn đi từ 27 đến 83, và đỉnh của kẻ săn đến sau đỉnh của con mồi 1,69 năm. Trung bình trong một vòng là 500 con mồi và 50 kẻ săn, đúng bằng mức nghỉ. Một đại lượng, là $V$ trong chương trình, phải giữ nguyên dọc theo một vòng. Trong 40 năm nó đổi chưa tới một phần tỉ, nên chương trình giải phương trình tốt.

*Điều nó bỏ qua.* Con mồi không có giới hạn riêng, và kẻ săn không bao giờ no. Mỗi cú đẩy đưa hai loài sang vòng mới, và không gì kéo chúng về. Số con vật thật là số nguyên, nên vài kẻ săn có thể chết hết vì rủi ro.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F5/predprey -prey 3000`. Một vòng mất 12,67 năm, con mồi giảm còn 7,5, kẻ săn còn 4,0, nhưng hai trung bình vẫn thế. Sau đó hãy chạy với `-fishing 0.2`, tức là lấy đi cùng một tỉ lệ của cả hai loài. Trước hết hãy nói loài nào có trung bình cao hơn trước.
:::

Vì sao lại như vậy? Trong mô hình, mỗi loại bị loại kia giữ lại. Để có một con sinh ra cho mỗi con chết đi, kẻ săn mồi cần một lượng con mồi cố định. Khi lưới giết cả kẻ săn mồi, những con còn lại phải ăn khá hơn, nên phải có nhiều con mồi hơn. Phần con mồi được lợi nhờ bớt kẻ săn mồi lớn hơn phần lưới lấy đi. @fig:f5-09-fishing đặt các khu chợ cạnh mô hình.

::: figure fig:f5-09-fishing {fig=f5-09-fishing width=1 alt="Phần a: phần của cá mập và cá đuối từ 1910 đến 1923, chấm đặc cho Trieste và ô vuông rỗng cho Fiume, với các năm 1914 đến 1918 tô xám. Fiume tăng từ 12 lên 36 phần trăm năm 1918 rồi giảm còn 11, Trieste đi từ 6 lên 20 năm 1919 rồi về 10. Phần b: một vòng quanh 16 con mồi và 3,5 kẻ săn mồi khi đánh cá nhiều, và một vòng quanh 12 và 4,5 khi đánh cá ít."}
(a) Phần của selachian ở hai cảng, với thời chiến tô xám. Dữ liệu từ [@volterra1931]. (b) Mô hình: khi bớt đánh cá, tâm của vòng dời về phía ít con mồi hơn và nhiều kẻ săn mồi hơn. Các con số là bịa ra.
:::

## Chợ cá có chứng minh điều đó không?

Ở Fiume, phần trung bình của các năm 1915 đến 1918 là 25 phần trăm, và của các năm 1920 đến 1923 là 14. Ở Trieste nó là 10 phần trăm trong bốn năm trước chiến tranh và 13 trong các năm 1915 đến 1917. Hướng thay đổi thì đúng. Như thế cũng đáng kể, vì phỏng đoán theo lẽ thường là "không thay đổi".

Nhưng hãy nhìn lại, như những người phê bình đã sớm làm.

- **Một phần không phải là một số lượng.** Bảng không nói rằng ngoài biển có nhiều cá mập hơn.
- **Thuyền đã thay đổi.** Trong chiến tranh, những thuyền khác đi ra, tới những chỗ khác, với những tấm lưới khác.
- **Có ít con số từ trước đó.** Fiume không có số nào, và số của Venice năm 1905 đứng lẻ loi.
- **Bản thân vòng thì không thấy được.** Các trung bình là của cả một vòng, và không ai biết một vòng dài bao lâu ở vùng biển đó.

Chính D'Ancona về sau nghi ngờ cách đọc các số liệu thống kê, và Volterra tìm những phép thử tốt hơn trong những năm sau 1936 [@ginoux2018]. Vậy cá đã sinh ra mô hình, và chúng không chứng minh mô hình.

::: check chk:f5-09-more-boats
Trong vùng biển bịa ra, việc đánh cá tăng lên $f = 0.5$ mỗi năm. Hãy tìm cả hai trung bình. Chuyện gì xảy ra với kẻ săn mồi nếu $f$ lên tới 1,0?
:::
