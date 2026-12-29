---
title: Chu kì mà ánh sáng hiện ra
source: content/F7-laboratory-methods/09-copying/04-the-cycle-at-which-it-shows.md
source_hash: "8afbfc01"
translator: agent:f7-ch09
reviewed_by: ""
---

Năm 1993 Russell Higuchi và các cộng sự chĩa một máy quay phim vào một hàng ống đóng kín trong máy sao chép [@higuchi1993]. Trong các ống có một chất nhuộm sáng hơn khi nó nằm trong DNA mạch kép. Hết vòng này đến vòng khác, các ống vẫn tối. Rồi một ống bắt đầu sáng, và vài vòng sau đến ống kế tiếp. Những ống có nhiều DNA nhất lúc đầu sáng lên trước.

Cho đến lúc ấy người ta nhìn vào điểm cuối. Họ chạy các bản sao trên gel sau 30 hay 40 vòng rồi so sánh các vạch. Nhưng đến cuối thì nhiều ống đã tới đoạn bình nguyên, và ở đó khởi đầu giàu hay nghèo trông đều như nhau. Máy quay nhìn vào đường đi, và đường đi thì nhớ điểm khởi đầu.

## Nhìn ánh sáng

::: definition def:f7-09-qpcr (PCR định lượng) {lean="none: the name of a method"}
**PCR định lượng** là một phản ứng chuỗi polymerase trong đó lượng DNA được theo dõi bằng ánh sáng sau mỗi chu kì, để tìm ra số phân tử lúc đầu.
:::

*Cái gì được đo?* Ánh sáng của một ống sau mỗi vòng. Một chất nhuộm hay một đầu dò phát sáng tạo ra nó, và Chương 8, Ánh sáng, kể ánh sáng ấy sinh ra thế nào.

Trong nhiều vòng, ánh sáng này chìm trong ánh sáng mờ của chính cái ống. Rồi nó vượt lên. Hãy kẻ một đường nằm ngang cắt mọi đường cong, ở dưới thấp, nơi chúng vẫn còn leo tự do. Đường ấy là *ngưỡng*. Mỗi đường cong cắt nó ở một chỗ nào đó, thường là giữa hai vòng nguyên.

::: definition def:f7-09-quantification-cycle (Chu kì định lượng) {lean="none: a rule of measurement"}
**Chu kì định lượng** của một ống là số chu kì mà tại đó ánh sáng của nó chạm đến ngưỡng. Kí hiệu của nó là $C_q$. Nó không nhất thiết là một số nguyên.
:::

$C_q$ *nhỏ* nghĩa là lúc đầu có *nhiều* DNA. Hãy tự nhủ điều này hai lần, vì đây là chỗ người ta hay trượt.

## Một dãy pha loãng

Lấy một dung dịch và pha loãng còn một phần mười, rồi lại pha loãng cái này còn một phần mười, và cứ thế. Đó là một chuỗi [[dilution|pha loãng]]. Các đường cong sẽ nằm cách nhau bao xa?

::: example ex:f7-09-tenfold-steps (Mười lần là bao nhiêu chu kì?)
Tại ngưỡng mọi ống chứa cùng một số phân tử. Ống loãng hơn phải bù lại một thừa số mười. Nó làm việc ấy trong $k$ chu kì với $(1+p)^k = 10$. Lấy lôgarit của cả hai vế: $k \ln(1+p) = \ln 10$. Với $p = 1$ ta được
$$ k = \frac{\ln 10}{\ln 2} = 3.32. $$
Với $p = 0.9$ thì lâu hơn:
$$ k = \frac{\ln 10}{\ln 1.9} = 3.59. $$
:::

@fig:f7-09-dilution-series (a) cho thấy một dãy như thế, do một chương trình vẽ: nó sao chép với $p = 1$, thêm một chút nhiễu và một đoạn bình nguyên. Năm đường cong có cùng hình dạng và cách nhau 3,32 chu kì. Đến cuối chúng nhập lại với nhau.

::: figure fig:f7-09-dilution-series {fig=f7-09-dilution-series width=1 alt="Phần a: ánh sáng theo chu kì từ 0 đến 40 cho năm ống có một triệu, 100 000, 10 000, 1 000 và 100 phân tử. Năm đường cong hình chữ S cùng hình dạng nối nhau ở những khoảng cách bằng nhau và kết thúc ở gần cùng một độ cao. Một ngưỡng đứt nét cắt chúng ở dưới thấp tại 14,9, 18,3, 21,6, 24,9 và 28,2. Phần b: chu kì định lượng theo số phân tử trên một thang mười lần. Năm điểm nằm trên một đường thẳng đi xuống có độ dốc âm 3,32, và một đường thứ hai, đứt nét, cho p bằng 0,9 đi xuống nhanh hơn, với độ dốc âm 3,59."}
Dữ liệu mô phỏng. (a) Năm ống, mỗi ống chứa một phần mười DNA của ống trước. Đường đứt nét là ngưỡng. (b) Nơi mỗi đường cong cắt ngưỡng, theo số phân tử lúc đầu. Đường đứt nét là cùng dãy ấy với $p = 0.9$.
:::

Phần (b) là một [[calibration-line|đường chuẩn]] như trong Chương 1 của tập này. Một ống chưa biết được đọc ngược từ đó, từ chu kì về số phân tử, và chỉ trong khoảng giữa mẫu đã biết đầu tiên và cuối cùng.

Độ dốc còn có một món quà thứ hai: nó cho biết $p$. Đường đi xuống dốc hơn nghĩa là cần nhiều chu kì hơn cho mỗi thừa số mười, tức là $p$ nhỏ hơn. Từ $(1+p)^k = 10$ suy ra $p = 10^{1/k} - 1$, trong đó $k$ là độ dốc bỏ đi dấu trừ.

::: example ex:f7-09-slope-to-p (Đọc p từ độ dốc)
Hai dãy pha loãng (số đặt ra) cho các đường thẳng có độ dốc $-3.45$ và $-3.10$. Dãy thứ nhất cho $p = 10^{1/3.45} - 1 = 0.95$, và dãy thứ hai cho $p = 10^{1/3.10} - 1 = 1.10$.

Một phân tử không thể được chép quá một lần trong một vòng. Vậy $p$ bằng 1,10 không phải là sao chép giỏi hơn. Nó là dấu hiệu rằng dãy có gì đó sai, chẳng hạn pha loãng sai, hoặc trong các mẫu đậm có một chất làm enzyme chậm lại.
:::

## Lại protein X: có bao nhiêu thông điệp?

Tấm áp phích ở Chương 1 nói rằng Hsp104 tăng lên gấp ba khi nấm men đi từ 25 °C sang 37 °C. Tế bào có làm ra nhiều thông điệp hơn không, tức là RNA được chép từ gene *HSP104*? Việc chép một gene thành RNA như vậy là [[transcription>|phiên mã]].

DNA polymerase cần một khuôn DNA. Vì vậy trước hết một enzyme khác viết RNA ngược lại thành DNA. Sau đó các ống được nạp như trước. Ở mỗi nhiệt độ có ba mẻ cấy. Để biết mỗi ống có nhận cùng một lượng RNA không, người ta đo thêm một thông điệp thứ hai, thứ không đổi theo độ ấm.

| | 25 °C, mẻ cấy 1, 2, 3 | Trung bình | 37 °C, mẻ cấy 1, 2, 3 | Trung bình |
| --- | --- | --- | --- | --- |
| $C_q$ của thông điệp của X | 24,0, 24,2, 23,8 | 24,0 | 20,6, 20,9, 20,6 | 20,7 |
| $C_q$ của một thông điệp không đổi | 19,0, 19,1, 18,9 | 19,0 | 19,0, 19,2, 18,8 | 19,0 |

::: example ex:f7-09-message-of-x (Từ chu kì đến tỉ số)
*Ví dụ với số đặt ra.* Thông điệp không đổi có cùng trung bình ở cả hai nhiệt độ, 19,0. Vậy các ống đã nhận lượng RNA bằng nhau, và không phải hiệu chỉnh gì.

Trong tế bào ấm, thông điệp của X hiện ra sớm hơn $24.0 - 20.7 = 3.3$ chu kì. Với $p = 1$ mỗi chu kì là một thừa số 2, vậy có gấp $2^{3.3} = 9.8$ lần: khoảng mười lần.

Với $p = 0.9$ mỗi chu kì là một thừa số 1,9, và cũng những ống ấy sẽ nói $1.9^{3.3} = 8.3$.
:::

Vậy thông điệp tăng lên khoảng mười lần, còn protein tăng ba lần. Có phải một trong hai phương pháp sai? Không. Một protein có thể ở lại trong tế bào rất lâu sau khi thông điệp của nó đã mất, và một thông điệp có thể phải đợi đến lượt mình ở ribosome. Một bài báo đo thông điệp thì chưa đo protein.

Hãy để ý những gì ví dụ đã giả định mà không nói ra: cùng một $p$ cho cả hai nhiệt độ và cho mọi vòng cho đến ngưỡng, và một thông điệp thứ hai không đổi.

## Nó hỏng ở đâu, và nên hỏi gì

*Việc sao chép hai đoạn không giống nhau.* Hai gene khác nhau có $p$ riêng của mỗi gene, và bạn đã thấy ở @sec:thirty-doublings một khác biệt nhỏ gây ra điều gì.

*Chất nhuộm không phân biệt.* Một chất nhuộm nằm trong DNA mạch kép sẽ sáng với bất kì DNA nào, kể cả một đoạn sai hay những mồi đã chép lẫn nhau. Đến cuối, máy có thể làm ấm các ống từ từ và xem hai mạch rời nhau ở nhiệt độ nào. Hai loại sản phẩm rời nhau ở hai nhiệt độ.

*Trong RNA có lẫn DNA.* Bản thân gene có mặt trong mỗi tế bào. Nếu một ít còn lại trong mẫu, nó được chép y như thông điệp. Đối chứng là một ống trong đó enzyme viết RNA thành DNA bị bỏ ra. Ống ấy phải còn tối thêm nhiều chu kì nữa.

*Có thứ gì đó trong mẫu làm enzyme chậm lại.* Cây và đất có đầy những chất như thế. Các ống hiện ra muộn và trông có vẻ nghèo. Một lượng đã biết của DNA lạ, thêm vào mỗi mẫu, cũng sẽ hiện ra muộn.

Có một danh sách những điều mà một bài báo nên nói ra để người khác xét được nó [@bustin2009]. Với người đọc, năm câu hỏi làm được phần lớn công việc. $p$ là bao nhiêu, và tìm ra bằng cách nào? Bao nhiêu *mẻ cấy*, chứ không phải bao nhiêu ống? Thông điệp nào được coi là không đổi, và ai đã chứng tỏ điều đó? Ống nước có tối không? Và sự khác nhau có lớn hơn sự khác nhau giữa hai mẻ cấy cùng loại không?

::: check chk:f7-09-read-cq
Hai mẫu nấm men cho $C_q = 26.1$ và $C_q = 22.1$ với một thông điệp, và 18,0 và 19,0 với một thông điệp không đổi. Cho $p = 1$. (a) Theo các con số trần, mẫu nào có nhiều thông điệp thứ nhất hơn, và gấp bao nhiêu lần? (b) Hai ống không nhận cùng một lượng RNA. Ống nào nhận nhiều hơn, và gấp bao nhiêu? (c) Sau khi hiệu chỉnh còn lại tỉ số nào?
:::
