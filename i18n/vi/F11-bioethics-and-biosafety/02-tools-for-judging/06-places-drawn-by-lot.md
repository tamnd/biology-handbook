---
title: Chỗ chia bằng bốc thăm
source: content/F11-bioethics-and-biosafety/02-tools-for-judging/06-places-drawn-by-lot.md
source_hash: "485d7d57"
translator: agent:f11-ch02
reviewed_by: ""
---

Bác sĩ phẫu thuật ở Seattle kể với nhà báo rằng hội đồng đã "nghiêm túc bàn đến việc chọn ứng viên bằng cách rút thăm" [@alexander1962]. Bảy người đã không làm thế.

## Bốc thăm hứa điều gì

Hãy bỏ tên của mười người vào một chiếc bát, trộn lên, rồi rút ba tên. Ta gọi lần bốc thăm là *công bằng* khi mọi nhóm ba tên đều có khả năng như nhau. Ai được rút trước, hay mảnh giấy của ai bỏ vào sau cùng, có quan trọng không?

::: proposition prop:f11-02-a-fair-lot (Một lần bốc thăm công bằng)
Cho $k$ chỗ được bốc thăm giữa $n$ người, với $0 \le k \le n$ và $n \ge 1$, sao cho mỗi nhóm $k$ người có khả năng như nhau. Khi đó mỗi người được một chỗ với xác suất $k/n$, dù các tên được liệt kê hay được rút theo thứ tự nào.
:::

::: proof
Có $\binom{n}{k}$ nhóm gồm $k$ người, tất cả có khả năng như nhau. Hãy lấy một người. Nếu $k = 0$ thì không có chỗ nào, và xác suất là $0 = 0/n$. Nếu $k \ge 1$, hãy đếm các nhóm có người này: $k - 1$ thành viên còn lại lấy từ $n - 1$ người khác, nên có $\binom{n-1}{k-1}$ nhóm như vậy. Xác suất là
$$ \frac{\binom{n-1}{k-1}}{\binom{n}{k}} = \frac{(n-1)!}{(k-1)!\,(n-k)!} \cdot \frac{k!\,(n-k)!}{n!} = \frac{k}{n}. $$
Phép đếm không hề hỏi cái tên đứng ở đâu, nên xác suất như nhau với mọi người và mọi thứ tự.
:::

Máy tính có thể kiểm tra phép đếm này. Nó không thể kiểm tra rằng bốc thăm là cách chọn *đúng*. **Một việc có đúng hay không thì không phải là một định lí.** Điều đó cần một câu giá trị.

::: example ex:f11-02-seattle-by-lot (Seattle bằng cách bốc thăm)
Có năm ứng viên và hai chỗ, nên xác suất của mỗi người đáng ra là $2/5 = 0.4$.

Hãy tính bằng tay. Số Một được rút đầu tiên với xác suất $1/5$. Hoặc một người khác được rút trước, với xác suất $4/5$, rồi Số Một được rút trong bốn người còn lại, với xác suất $1/4$. Gộp lại là $1/5 + 4/5 \times 1/4 = 0.4$.
:::

::: simulation sim:f11-02-fair (Mười người và ba chỗ) {sim=fair}
Chương trình `fair` chia ba chỗ cho mười người tự đặt ra theo bốn cách, mỗi cách 100 000 lần, rồi đếm xem ai được chỗ. Khi bốc thăm, mỗi người được chỗ trong 0,296 đến 0,303 số lần, gần với $3/10$. Khi danh sách tên xếp theo thứ tự khác, con số là 0,298 đến 0,302. Trong cách xếp hàng, người số 1 ở cách 10 phút, người số 10 ở cách 100 phút, và mỗi người rời nhà vào một lúc ngẫu nhiên trong vòng một giờ. Người số 1 được chỗ trong 0,928 số lần, còn người số 9 và số 10 không lần nào được. Một hội đồng cho mỗi người nhóm A trọng số gấp ba lần một người nhóm B. Khi đó một người nhóm A được chỗ trong khoảng 0,43 đến 0,44 số lần, còn một người nhóm B trong 0,16 đến 0,17. Chương trình cũng liệt kê cả 120 nhóm ba người trong mười người. Mỗi người có mặt trong 36 nhóm, và đó chính là $3/10$ mà không cần đến ngẫu nhiên.

*Điều nó bỏ qua.* Những người này chỉ khác nhau ở đường đi và ở nhóm, còn khoảng cách và trọng số là tự đặt ra. Ngoài đời, có người cần chỗ ấy hơn người khác, và có người không hề nghe nói đến cuộc bốc thăm. Chương trình chỉ đếm số chỗ. Nó không thể quyết định cơ hội bằng nhau có phải là cách chia đúng hay không.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F11/fair -weight 1`. Bây giờ hội đồng không ưu tiên ai, và kết quả của nó giống như bốc thăm. Sau đó hãy chạy với `-late 600`, để mỗi người rời nhà trong vòng mười giờ. Trước khi xem kết quả, hãy nói cách xếp hàng bây giờ có công bằng không.
:::

## Khi nào thì bốc thăm là công bằng?

Bà nội trợ ở thị trấn xa sẽ có cùng cơ hội như người có cơ sở kinh doanh. Sẽ không ai phải nói một lời về nhà thờ, thu nhập hay chuyện tái hôn. Đó là điều bốc thăm làm được: nó giữ những lí do xấu ở bên ngoài.

Nó cũng giữ cả những lí do tốt ở bên ngoài. Nếu một trong mười người sẽ chết đêm nay còn những người kia chờ được một tháng, thì rút thăm mà không nhìn đến điều đó là một cách chọn kém. Vậy bốc thăm có chỗ của nó khi ba điều sau đều đúng (@fig:f11-02-when-to-draw).

1. Không thể xoá sự khan hiếm kịp lúc, và đã có người tìm cách.
2. Những lí do mà ai cũng chấp nhận được, chẳng hạn mức cần kíp hay việc điều trị có tác dụng không, đã được dùng trước, và sau đó vẫn còn nhiều người hơn số chỗ.
3. Việc bốc thăm diễn ra công khai, để ai cũng kiểm tra được.

::: figure fig:f11-02-when-to-draw {fig=f11-02-when-to-draw width=1 alt="Một con đường có ba câu hỏi, từ trên xuống dưới. Thứ nhất: có tìm kịp thêm chỗ không? Có thì rẽ phải: hãy tìm, và không ai phải chọn. Không thì đi xuống. Thứ hai: những lí do ai cũng chấp nhận có phân xử được không? Có thì rẽ phải: hãy dùng chúng, mức cần kíp, hay việc điều trị có tác dụng không. Không thì đi xuống. Thứ ba: ai cũng kiểm tra được cách bốc thăm không? Không thì rẽ phải: mở cửa đã, rồi hỏi lại. Có thì đi xuống, đến một chiếc bát đựng những mảnh giấy và chữ bốc thăm."}
Ba câu hỏi trước khi bốc thăm.
:::

Và bốc thăm *không* nói rằng mọi nhu cầu đều bằng nhau. Nó nói rằng ta không còn lí do tốt nào để xếp người này trước người kia, hoặc rằng ta không tin chính mình khi dùng những lí do còn lại.

## Bốc thăm có trọng số

Mùa xuân năm 2020, một thuốc mới chống COVID-19, remdesivir, bị khan hiếm. Một nhóm 21 bệnh viện ở Pennsylvania có 55 liều trình cho 93 bệnh nhân. Bác sĩ Douglas White và các cộng sự đã viết một kế hoạch cùng với người dân trong cộng đồng. Tên được rút ngẫu nhiên, và cơ hội của mỗi người không như nhau [@white2022].

- Thêm một phần tư cho người sống ở một khu vực rất khó khăn, để bù lại một phần gánh nặng bệnh tật lớn hơn ở đó.
- Thêm một phần tư cho lao động thiết yếu, chẳng hạn y tá và những người giữ cho cửa hàng, xe buýt tiếp tục hoạt động, vì họ đã chịu rủi ro thay người khác.
- Còn một nửa cho người được dự đoán sẽ chết vì một bệnh khác trong vòng một năm.
- Còn một nửa cho người đang thở máy, sau khi có các nghiên cứu cho thấy thuốc ít có tác dụng hơn với họ.

::: example ex:f11-02-weighted (Một cơ hội với hai trọng số)
Bài báo đưa ra trường hợp này. Thuốc đủ cho một nửa số bệnh nhân, nên xác suất ban đầu là 0,5. Một bệnh nhân là lao động thiết yếu ở một khu vực rất khó khăn. Cả hai trọng số được cộng vào: $0.5 \times (1 + 0.25 + 0.25) = 0.75$.

Sau đó một máy tính rút một số nguyên từ 1 đến 100. Đến 75 thì bệnh nhân được thuốc. Số rút ra là 11.
:::

@fig:f11-02-loaded-slips cho thấy các trọng số đã làm được gì. Với 41 bệnh nhân ở các khu vực rất khó khăn, xác suất trung bình là 57 phần trăm, còn bốc thăm không trọng số thì đã cho 48. Ai cũng còn một cơ hội [@white2022].

::: figure fig:f11-02-loaded-slips {fig=f11-02-loaded-slips width=1 alt="Các thanh cho ba nhóm bệnh nhân, với cơ hội được thuốc tính bằng phần trăm, trên thang từ 0 đến 70. Khu vực rất khó khăn, 41 người: 57 khi có trọng số, 48 khi không có. Lao động thiết yếu, 19 người: 60 khi có trọng số, 47 khi không có. Gần cuối đời, 8 người: 26 khi có trọng số, 42 khi không có."}
Xác suất trung bình trong lần bốc thăm năm 2020 [@white2022]. Các thanh màu xám là của một lần bốc thăm không trọng số.
:::

## Ai không đồng ý, và vì sao

*Quá nhiều trọng số.* Có người nói rằng trọng số nào cũng tuỳ tiện: vì sao là một phần tư mà không phải một nửa? Lynn Jansen và Steven Wall, những người bảo vệ kế hoạch, đáp rằng không con số nào tìm ra được ở bàn giấy. Các trọng số phải công khai, để người ta có thể tranh cãi về chúng và thay đổi chúng [@jansen2021].

*Quá ít lí do.* Người khác nói rằng bốc thăm có thể trao thuốc cho một người mà thuốc hầu như không giúp được, trong khi một người sẽ sống nhờ nó thì phải chịu thiếu. Họ muốn có thứ tự giữa các nhóm. Jansen và Wall trả lời rằng khi ấy một người ở nhóm thấp không còn cơ hội nào cả [@jansen2021].

*Sai cấp độ.* Một khu vực không phải là một con người, và một nghề cũng không. Bác sĩ Colette DeJong lưu ý rằng một y tá bên giường bệnh và một bác sĩ ít gặp bệnh nhân đều được tính là lao động thiết yếu, với cùng một trọng số [@dejong2020].

::: check chk:f11-02-when-to-draw
Ở đây bốc thăm có phải là một cách chọn tốt không? Hãy nêu lí do cho từng trường hợp. (a) Hai người cần một giường ở khoa hồi sức tích cực, và một trong hai người chờ được đến tối. (b) Một trường có 30 chỗ cho một chuyến đi và 90 học sinh muốn đi. (c) Một bệnh viện có 5 liều, 20 bệnh nhân, và ở thị trấn bên cạnh có một kho với 100 liều.
:::

## Thực hành: mười người và ba chỗ

::: lab lab:f11-02-ten-places (Mười người, ba chỗ, bốn quy tắc) {kind=activity kit=kitchen hazard=0 minutes=50 days=1 replicates=2 people=none control="hai mươi lần rút nữa với các mảnh giấy được bỏ vào bát theo thứ tự ngược lại; các tỉ lệ phải khớp với hai mươi lần rút đầu"}
*Câu hỏi.* Theo từng quy tắc trong bốn quy tắc, ai được một chỗ, và mỗi lần ai là người mất?

*Dự đoán của bạn.* Quy tắc nào công bằng nhất? Hãy ghi ra.

::: safety
Không có gì trong bài thực hành này làm bạn bị đau. Mười người này là bịa ra. Nếu trong nhà bạn có người đang chờ được điều trị, có lẽ bạn sẽ muốn không làm bài này.
:::

*Bạn cần.* Bộ dụng cụ 0, nhà bếp: giấy, bút chì, kéo và một chiếc bát.

"Được giúp" là số người, trong 100 người giống người này, mà việc điều trị có tác dụng.

| Người | đến thứ | số giờ đi đường | số ngày chờ được | được giúp, trên 100 | số người sống dựa vào họ |
| --- | --- | --- | --- | --- | --- |
| A | 1 | 0,5 | 60 | 70 | 0 |
| B | 2 | 0,5 | 30 | 55 | 2 |
| C | 3 | 1 | 90 | 80 | 1 |
| D | 4 | 1 | 14 | 40 | 3 |
| E | 5 | 2 | 45 | 90 | 0 |
| F | 6 | 2 | 10 | 60 | 0 |
| G | 7 | 3 | 75 | 85 | 4 |
| H | 8 | 4 | 7 | 30 | 1 |
| I | 9 | 5 | 21 | 75 | 0 |
| J | 10 | 6 | 12 | 50 | 5 |

*Các bước.*

1. Chia ba chỗ theo *hàng chờ*: ai đến trước.
2. Chia theo *mức cần kíp*: ai chờ được ít ngày nhất.
3. Chia theo *kết quả*: việc điều trị thường có tác dụng nhất với ai.
4. Chia bằng *bốc thăm*: viết mười chữ cái lên mười mảnh giấy cùng cỡ, gấp lại, trộn lên, và rút ba mảnh. Làm như vậy hai mươi lần, và đếm xem mỗi chữ cái được rút bao nhiêu lần.
5. *Đối chứng.* Bỏ các mảnh giấy vào bát theo thứ tự ngược lại và rút thêm hai mươi lần nữa.
6. Với mỗi quy tắc, hãy ghi ra ai mất nhiều nhất, và vì sao.

*Từ số đếm đến đồ thị.* Vẽ một thanh cho mỗi chữ cái: trong 40 lần rút, nó được một chỗ bao nhiêu lần. Kẻ một đường ở mức 12, vì $40 \times 3/10 = 12$.

*Điều gì có thể sai.* Những mảnh giấy gấp khác nhau. Không phải thanh nào cũng đến 12: đó là do ngẫu nhiên. Bài thực hành này được viết cho cuốn sách, và chưa ai làm thử.

*Rồi hãy hỏi.* Bạn đã muốn dùng cột nào mà không quy tắc nào dùng đến?
:::
