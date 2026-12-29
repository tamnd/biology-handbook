---
title: Hai mươi nghìn ống tí hon
source: content/F7-laboratory-methods/09-copying/06-twenty-thousand-tiny-tubes.md
source_hash: "b497ec1f"
translator: agent:f7-ch09
reviewed_by: ""
---

Lấy một giọt nước to bằng hạt gạo. Lắc nó với dầu theo đúng cách, và nó vỡ thành 20 000 giọt nhỏ, tất cả cùng một cỡ, mỗi giọt chỉ một nanôlít [@hindson2011]. Nếu giọt lớn chứa vài nghìn phân tử DNA thì bây giờ hầu hết các giọt nhỏ chứa một, hai hoặc không phân tử nào. Hãy sao chép trong tất cả các giọt cùng một lúc. Giọt nào có ít nhất một phân tử thì cuối cùng sáng lên. Giọt không có phân tử nào thì vẫn tối.

Bây giờ hãy đếm. Bạn không cần đường cong, không cần ngưỡng, không cần độ dốc. Bạn cần hai con số: có bao nhiêu giọt, và bao nhiêu giọt tối.

::: definition def:f7-09-digital-pcr (PCR kĩ thuật số) {lean="none: the name of a method"}
**PCR kĩ thuật số** chia một mẫu vào nhiều ống, giếng hay giọt nhỏ, sao cho một phần trong số đó hoàn toàn không chứa khuôn. Sau khi sao chép, mỗi giọt được đọc là sáng hay tối, và số phân tử được tìm từ tỉ lệ các giọt tối.
:::

Nó được gọi là kĩ thuật số vì mỗi giọt chỉ nói có hoặc không.

## Vì sao không thể đếm các giọt sáng

Giả sử 13 000 trên 20 000 giọt sáng lên. Có phải đã có 13 000 phân tử? Thật ra có nhiều hơn. Vài giọt chứa hai hay ba phân tử, mà chúng chỉ sáng một lần. Các giọt tối không gặp rắc rối này: tối nghĩa là không có phân tử nào, và không nghĩa gì khác. Vậy chính các giọt tối mang số đếm.

Tỉ lệ nào vẫn tối? Hãy ném 10 hạt đậu vào 10 cái cốc mà không nhìn, sao cho hạt nào cũng rơi vào một cái cốc. Bạn có thể nghĩ rằng mỗi cốc nhận một hạt. Hãy thử xem, và khoảng một phần ba số cốc vẫn trống.

::: proposition prop:f7-09-empty-wells (Tỉ lệ các giếng trống)
$N$ phân tử rơi vào $w$ giếng. Mỗi phân tử rơi vào mỗi giếng với cùng một xác suất, và nó không để ý các phân tử khác ở đâu. Khi đó tỉ lệ kì vọng của các giếng trống là $(1 - 1/w)^N$.

Giả sử trung bình mỗi giếng có $m$ phân tử, tức là $N = mw$. Nếu $m$ giữ nguyên còn số giếng ngày càng nhiều, thì tỉ lệ này đến gần $e^{-m}$ bao nhiêu tuỳ ý. Vậy tỉ lệ các giếng trống cho biết trung bình $m$.
:::

::: proof
*Một giếng, một phân tử.* Phân tử rơi vào giếng này với xác suất $1/w$. Nó trượt khỏi giếng với xác suất $1 - 1/w$.

*Một giếng, mọi phân tử.* Giếng trống nếu mỗi phân tử trong $N$ phân tử đều trượt. Các phân tử không để ý đến nhau, nên các xác suất nhân với nhau: $(1 - 1/w)^N$.

*Mọi giếng.* Mỗi giếng trống với cùng xác suất ấy. Vậy trung bình đó là tỉ lệ các giếng trống. Đây là phần thứ nhất.

*Nhiều giếng.* Đặt $N = mw$ và lấy lôgarit tự nhiên của tỉ lệ: $mw \ln(1 - 1/w)$. Với một số $x$ từ 0 đến 1/2 ta có $-x - x^2 \le \ln(1-x) \le -x$. Lấy $x = 1/w$ và nhân với $mw$. Khi đó lôgarit nằm giữa $-m - m/w$ và $-m$. Khi $w$ lớn lên, $m/w$ dần về 0, và lôgarit dần về $-m$. Vậy bản thân tỉ lệ dần về $e^{-m}$.

*Đi ngược lại.* Số $e^{-m}$ nhỏ đi khi $m$ lớn lên. Vậy mỗi tỉ lệ chỉ thuộc về một trung bình, và $m$ là số đối của lôgarit tự nhiên của tỉ lệ.
:::

Với 10 hạt đậu, tỉ lệ là $0.9^{10} = 0.349$, còn $e^{-1} = 0.368$. Với 20 000 giọt thì hai số khớp nhau đến bốn chữ số.

::: example ex:f7-09-count-the-dark (Đếm các phân tử)
*Ví dụ với số đặt ra.* Trong 20 000 giọt có 7 000 giọt vẫn tối. Tỉ lệ của chúng là $7000/20000 = 0.35$. Vậy số phân tử trung bình trong một giọt là
$$ m = -\ln 0.35 = 1.05. $$
Trong tất cả các giọt cộng lại có
$$ 20000 \times 1.05 = 21000 $$
phân tử. Số giọt sáng chỉ là 13 000. Nếu đếm chúng, bạn đã bỏ sót 8 000 phân tử, hơn một phần ba.
:::

@fig:f7-09-dark-wells cho thấy cả hai nửa của ý này.

::: figure fig:f7-09-dark-wells {fig=f7-09-dark-wells width=1 alt="Phần a: một bãi gồm 200 giếng tròn nhỏ với các phân tử do một chương trình ném vào, trung bình 1,05 phân tử cho mỗi giếng. Các giếng có một hay nhiều phân tử thì sáng, và vài giếng chứa hai, ba hay bốn chấm. 70 giếng tối và trống. Phần b: tỉ lệ giếng tối theo số phân tử trung bình trong một giếng. Đường cong đi từ 1 xuống về phía 0. Một lối đi đứt nét dẫn từ tỉ lệ 0,35 ngang sang đường cong rồi xuống 1,05."}
(a) Một chương trình đã ném 210 phân tử vào 200 giếng. Các giếng sáng chứa ít nhất một phân tử, các chấm cho biết có bao nhiêu. (b) Đường cong $e^{-m}$, và lối về từ tỉ lệ 0,35 đến trung bình 1,05. Dữ liệu mô phỏng.
:::

::: simulation sim:f7-09-drops (Đếm bằng những giếng trống) {sim=drops}
Chương trình `drops` cho các phân tử rơi ngẫu nhiên vào 20 000 giếng nhỏ. Người đọc chỉ thấy giếng nào trống và tính ngược lại trung bình $m$ bằng $-\ln(\text{share of empty wells})$, tức trừ logarit tự nhiên của tỉ lệ giếng trống. Chương trình làm việc này 400 lần cho mỗi trung bình và ghi kết quả vào `sims/F7/drops/out/`. Ở trung bình 0,69, một nửa số giếng trống, 50,17 phần trăm. Ở trung bình 1, con số ấy là 36,79 phần trăm, và người đọc tìm được 1,000 với độ phân tán 0,006. Độ phân tán này chỉ do các giếng gây ra. Khi mỗi mẫu được lấy ngẫu nhiên từ một ống lớn, độ phân tán là 0,009. Ở trung bình 6, chỉ 0,25 phần trăm số giếng trống, khoảng 50 giếng, và độ phân tán là 0,14. Vậy phương pháp này đếm tốt nhất khi có nhiều giếng trống và cũng có nhiều giếng không trống.

*Điều nó bỏ qua.* Các giọt thật không bằng nhau về kích thước. Có phân tử nằm trong giếng mà không cho ánh sáng, và có giếng phát sáng dù không có phân tử nào. Chương trình biết giếng nào trống. Một cái máy thì phải đặt một ranh giới giữa tối và sáng.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F7/drops -wells 200`. Ở trung bình 0,69, độ phân tán tăng từ 0,004 lên 0,040, vì số giếng ít hơn 100 lần. Ở trung bình 6, không giếng nào trống trong 236 trên 400 lần chạy. Hãy nói người đọc còn có thể kết luận được gì từ một lần chạy như vậy.
:::

## Số đếm chắc đến đâu?

Phân tử rơi vào giọt nào là do may rủi, nên một giọt lớn thứ hai của cùng dung dịch cho một số giọt tối khác. Trong $w$ giọt với tỉ lệ tối $s$, số giọt tối có độ lệch chuẩn $\sqrt{w\,s(1-s)}$.

Với ví dụ trên, nó là $\sqrt{20000 \times 0.35 \times 0.65} = 67$ giọt trong 7 000. Tính tiếp đến cùng, nó làm số đếm bất định một chút dưới 1 phần trăm, khoảng 200 phân tử trong 21 000. Một đường cong lệch đi nửa chu kì thì sai một thừa số $2^{0.5} = 1.41$.

Đây là điều mà các ống tí hon làm tốt: *những khác biệt nhỏ*. Có 21 000 hay 23 000 phân tử? Các đường cong khó nói được, còn các giọt thì nói được.

## Điều gì phải đúng, và nó hỏng ở đâu

*Các giọt có cùng một cỡ.* Nếu vài giọt to, chúng đón nhiều phân tử hơn, và quy tắc bị lệch.

*Một phân tử là đủ để làm một giọt sáng.* Ở đây $p$ trở lại qua cửa bên. Nó không cần giống nhau ở mọi giọt, vì chỉ điểm cuối là đáng kể. Nhưng một giọt mà phân tử của nó không bao giờ được chép thì vẫn tối, và khi đó số đếm quá thấp.

*Các phân tử không dính vào nhau.* Hai bản của một gene trên cùng một mảnh DNA dài rơi vào một giọt và được đếm là một.

*Phải có giọt tối, và phải có giọt sáng.* Nếu tất cả đều sáng, bạn chỉ biết rằng có nhiều phân tử. Hãy pha loãng mẫu rồi làm lại.

Và mối ngờ cũ vẫn còn đó. Một giọt sáng không nói phân tử của nó từ đâu đến. Các giọt của nước sạch phải tối, tất cả hay gần như tất cả, và bài báo nên cho biết số giọt sáng trong đó.

Ý tưởng này già hơn các giọt. Năm 1992 Pamela Sykes và các cộng sự pha loãng một mẫu cho đến khi vài ống không có bản sao nào, và họ đếm từ tỉ lệ ấy [@sykes1992]. Năm 1999 Bert Vogelstein và Kenneth Kinzler đặt tên cho phương pháp [@vogelstein1999].

Quy tắc này trở lại ở Chương 11, Đọc trình tự DNA. Ở đó các mảnh trình tự ngắn rơi lên một hệ gene, và tỉ lệ các chữ không bị mảnh nào rơi trúng cũng là $e^{-m}$ ấy.

::: check chk:f7-09-half-dark
(a) Một nửa trong 20 000 giọt là tối. Có bao nhiêu phân tử? (b) Một mẫu khác để lại 18 000 giọt tối. Có bao nhiêu phân tử? (c) Trong hai trường hợp, ở trường hợp nào thì số giọt sáng là một số đếm công bằng, và vì sao?
:::
