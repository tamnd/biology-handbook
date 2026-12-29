---
title: Vòi sen trả lời trễ
source: content/F5-mathematical-models-in-biology/08-rhythms/01-a-shower-that-answers-late.md
source_hash: "c9bf5be3"
translator: agent:f5-ch08
reviewed_by: ""
---

Bạn đứng cạnh một vòi sen cũ, tay để trong dòng nước. Nước đang 30 °C, còn bạn muốn 38 °C. Bạn vặn vòi về phía nóng, và chẳng có gì xảy ra. Thế là bạn vặn thêm. Rồi nước nóng tới, nóng quá mức, bạn vặn trở lại, và lúc đầu lại chẳng có gì xảy ra.

Bình đun chạy tốt, tay bạn cũng vậy. Chỗ rắc rối là đường ống. Dòng nước bạn cảm thấy bây giờ đã rời vòi từ một lúc trước, nên tay bạn đang trả lời một độ ấm đã cũ.

## Một bàn tay, ba đường ống

Hãy biến chuyện này thành một quy tắc đủ đơn giản để lập bảng. Thời gian đi theo từng bước. Ở mỗi bước, bàn tay xem độ lệch giữa dòng nước nó cảm thấy và 38 °C mà nó muốn. Rồi nó vặn vòi để bớt đi một nửa độ lệch ấy. Lúc đầu nước lạnh hơn 8 độ, tức là độ lệch $-8$.

Khi không có đường ống, tay cảm thấy nước của chính bước này. Với ống ngắn, nó cảm thấy nước của một bước trước, và với ống dài là nước của ba bước trước. Trước lúc bắt đầu, nước luôn lạnh hơn 8 độ.

| Bước | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Không trễ | $-8$ | $-4$ | $-2$ | $-1$ | $-0.5$ | $-0.3$ | $-0.1$ | $-0.1$ | $0$ |
| Trễ một bước | $-8$ | $-4$ | $0$ | $+2$ | $+2$ | $+1$ | $0$ | $-0.5$ | $-0.5$ |
| Trễ ba bước | $-8$ | $-4$ | $0$ | $+4$ | $+8$ | $+10$ | $+10$ | $+8$ | $+4$ |

Hãy tự điền dòng cuối cho tới bước 5. Từ bước 0 sang bước 1, tay cảm thấy $-8$ và cộng thêm 4. Ba bước sau nó cũng làm vậy, vì nước của thời điểm đầu vẫn còn trong ống. Nên độ lệch đi $-4$, $0$, $+4$, $+8$. Ở bước 2 nước đã vừa, mà tay vẫn vặn tiếp, vì nó đang cảm thấy nước lạnh cũ.

Ở bước 4 nó cảm thấy $-4$ và vẫn cộng thêm 2. Đến bước sau nó mới cảm thấy 0 và nghỉ, khi nước đã nóng quá 10 độ. @fig:f5-08-late-tap vẽ ba đường ống cạnh nhau.

::: figure fig:f5-08-late-tap {fig=f5-08-late-tap width=1 alt="Ba đồ thị độ ấm của nước theo 16 bước, đều bắt đầu từ 30 độ, có đường đứt nét ở 38 độ. Phần a leo tới đường ấy rồi ở lại. Phần b vượt qua một lần, cao hơn 2 độ, rồi lắng xuống. Phần c dao động trên dưới đường ấy, lên 48 rồi xuống 26 độ."}
Một quy tắc cho bàn tay, tính cho ba đường ống. Đường đứt nét: độ ấm mong muốn. Không có độ trễ thì nước lắng lại. Trễ ba bước thì mỗi lần dao động lớn hơn lần trước.
:::

Trong cả ba phần, quy tắc và sức của bàn tay đều như nhau. Chỉ có tuổi của tin tức là khác, và chính nó quyết định giữa đứng yên và dao động.

::: definition def:f5-08-time-delay (Độ trễ) {lean="none: a term for a feature of a model, with no statement to prove"}
**Độ trễ** là thời gian từ lúc một hệ thay đổi đến lúc phản ứng với thay đổi ấy có tác dụng. Ta viết nó là $\tau$, chữ Hi Lạp tau.
:::

## Những gì phải gặp nhau

Bàn tay làm ngược với độ lệch: lạnh quá thì làm ấm lên, nóng quá thì làm mát đi. Một vòng tác động mà trong đó phần thừa tự đẩy mình xuống gọi là [[negative-feedback>|điều hoà ngược âm tính]]. Chương 7, Công tắc, có loại kia, loại đẩy phần thừa lên và tạo ra hai trạng thái.

Điều hoà ngược âm tính nổi tiếng là giữ cho mọi thứ ổn định, và ở phần đầu của hình nó làm đúng thế. Ở phần cuối, cũng chính nó tạo ra dao động. Cú đẩy ra xa 38 °C đến từ một sự sửa chữa đã đúng ở ba bước trước.

Hai điều cùng quyết định: phản ứng mạnh bao nhiêu, và trễ bao nhiêu. Một bàn tay cẩn thận, chỉ bớt đi một phần mười độ lệch, có thể sống chung với ống dài. Sau đây là phép thử bằng giấy và bút chì.

::: lab lab:f5-08-late-tap (Lái một con số đến trễ) {kind=activity kit=kitchen hazard=0 minutes=30 days=1 replicates=3 people=others control="ba ván mà bạn chơi báo con số ngay lập tức"}
*Câu hỏi.* Tin tức đến trễ tới mức nào thì bạn không giữ yên được một con số nữa?

*Trước khi bắt đầu.* Hãy ghi độ trễ mà bạn nghĩ là quá dài đối với mình: 1, 3 hay 5 lượt. Không dùng nước. Bài này được viết cho cuốn sách và chưa có ai làm thử, nên các con số của nó còn bỏ ngỏ.

*Bạn cần.* Hai người, giấy, một cây bút chì và một con xúc xắc. Người chơi cùng đồng ý tham gia và có thể dừng bất cứ lúc nào.

*Các bước.*

1. Người chơi cùng giữ một con số kín, là độ ấm. Nó bắt đầu ở 30, còn bạn muốn 38.
2. Mỗi lượt bạn nói một mức thay đổi, một số nguyên bất kì từ $-10$ đến $+10$. Người kia cộng nó vào con số kín. Rồi người ấy tung xúc xắc: mặt 1 bớt con số đi một, mặt 6 thêm vào một.
3. Người kia nói cho bạn một con số, nhưng là con số cũ: của 0, 1, 3 hoặc 5 lượt trước. Bạn biết độ trễ. Trong những lượt đầu người ấy nói 30.
4. Chơi 20 lượt cho mỗi độ trễ, theo thứ tự rút thăm. Chơi mỗi độ trễ ba lần.
5. Vẽ các con số kín theo lượt.

*Đối chứng.* Những ván có độ trễ 0. Chúng cho thấy bạn lái giỏi đến đâu khi chỉ có xúc xắc quấy rầy.

*Bạn đo gì.* Độ lệch lớn nhất so với 38 trong các lượt từ 11 đến 20, cho mỗi ván.

*Cái gì có thể sai.* Bạn học dần từ ván này sang ván khác, nên thứ tự rút thăm là quan trọng. Ai biết quy tắc thì có thể cộng những thay đổi còn trong ống và thắng. Hãy để người khác chơi mà không nói trước điều này, và chơi xong thì nói cho họ biết.
:::

Một con người có thể nghĩ trước và chờ. Một quần thể thì không, một protein cũng không. Chúng trả lời những gì chạm tới chúng.

::: check chk:f5-08-strength-of-the-hand
Lấy ống dài, trễ ba bước, và một bàn tay chỉ bớt đi một phần mười độ lệch nó cảm thấy. Hãy điền độ lệch cho các bước từ 1 đến 4, bắt đầu từ $-8$. Đến bước 4 nước đã ấm lên bao nhiêu, và vì sao nguy cơ dao động nhỏ hơn?
:::

::: check chk:f5-08-find-the-pipe
Một thợ làm bánh nhìn vào số bánh bán được của ngày hôm kia. Nếu hôm đó kệ trống trơn, người ấy nướng nhiều hơn hôm qua mười ổ, còn nếu thừa nhiều thì nướng ít hơn mười ổ. Hãy nêu trạng thái, vòng điều hoà ngược và độ trễ. Bạn chờ đợi gì ở cửa hàng khi số khách tăng một lần rồi giữ nguyên?
:::
