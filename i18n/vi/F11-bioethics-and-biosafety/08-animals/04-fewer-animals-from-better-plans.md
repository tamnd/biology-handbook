---
title: Ít động vật hơn nhờ kế hoạch tốt hơn
source: content/F11-bioethics-and-biosafety/08-animals/04-fewer-animals-from-better-plans.md
source_hash: "bdc273e2"
translator: agent:f11-ch08
reviewed_by: ""
---

Năm 2009 Carol Kilkenny và các cộng sự đọc 271 bài báo về các nghiên cứu trên chuột cống, chuột nhắt và khỉ, làm bằng tiền công ở Anh và Hoa Kỳ. Chỉ 12 trên 100 bài nói rằng sự ngẫu nhiên đã quyết định con vật nào vào nhóm nào. Trong 48 bài được đọc kĩ hơn, không bài nào giải thích vì sao đã dùng chừng ấy con vật [@kilkenny2009]. Mục này chỉ cách tìm con số ấy trước khi làm nghiên cứu.

## Bạn ghép cặp từ cùng một lứa

Sau sáu tuần, khối lượng trung bình của chuột sống dưới đèn được so với khối lượng trung bình của chuột sống trong đêm tối. Các con chuột trong cùng một nhóm cũng khác nhau, và phương sai đo độ nhiễu này. Gọi $\sigma^2$ là phương sai của khối lượng trong mỗi nhóm. Với n con chuột trong mỗi nhóm, mỗi trung bình có phương sai $\sigma^2/n$, và hiệu của hai trung bình có phương sai bằng tổng của cả hai:
$$ \operatorname{Var}(D_{\text{ind}}) = \frac{2\sigma^2}{n}. $$

Muốn nó nhỏ, bạn có thể tăng n và dùng nhiều con vật hơn. Hoặc bạn có thể bỏ bớt một phần nhiễu. Một phần lớn sự khác nhau giữa các con chuột đến từ lứa của chúng: gene khác, chuột mẹ khác, tổ chật hay tổ rộng. Tập F4, Chương 11 cho hai con chuột cùng lứa làm việc như một cặp, mỗi nhóm một con, và so chúng với nhau. Phần nhiễu mà chúng có chung biến mất.

Hai con chuột cùng lứa giống nhau đến đâu được đo bằng tương quan r của chúng (Tập F4, Chương 14). Nó bằng 0 khi chúng không giống nhau hơn hai con chuột xa lạ, và gần 1 khi chúng gần như y hệt nhau.

::: proposition prop:f11-08-partners-save-animals (Bạn ghép cặp giúp bớt động vật)
Lấy n cặp, trong đó mỗi nhóm có một thành viên của mỗi cặp. Giả sử mỗi giá trị có phương sai $\sigma^2$, hai thành viên của một cặp có tương quan r, với $0 \le r < 1$, và các cặp khác nhau độc lập với nhau. Khi đó hiệu của hai trung bình có phương sai
$$ \operatorname{Var}(D_{\text{pair}}) = \frac{2\sigma^2}{n}\,(1-r). $$
Vậy bạn ghép cặp đạt được phương sai của một nghiên cứu có n con vật độc lập trong mỗi nhóm chỉ với $(1-r)\,n$ con vật trong mỗi nhóm.
:::

::: proof
Gọi $x_i$ và $y_i$ là giá trị của hai thành viên trong cặp i, và đặt $d_i = x_i - y_i$. Phương sai của một hiệu bằng tổng hai phương sai trừ đi hai lần hiệp phương sai. Hiệp phương sai của hai bạn ghép cặp là $r\sigma^2$, nên
$$ \operatorname{Var}(d_i) = \sigma^2 + \sigma^2 - 2r\sigma^2 = 2\sigma^2(1-r). $$
Hiệu của hai trung bình là trung bình của n giá trị $d_i$. Các cặp độc lập với nhau, nên phương sai của trung bình này bằng một phần n phương sai của một $d_i$, và đó là khẳng định thứ nhất. Với khẳng định thứ hai, hãy lấy m cặp. Phương sai của chúng là $2\sigma^2(1-r)/m$. Nó bằng $2\sigma^2/n$ khi $m = (1-r)\,n$.
:::

@fig:f11-08-partners vẽ quy tắc này.

::: figure fig:f11-08-partners {fig=f11-08-partners width=1 alt="Hình a: từ mỗi tổ trong bốn tổ, một con chuột lên kệ có đèn và một con xuống kệ tối; một đồng xu quyết định con nào. Hình b: số con vật cần dùng thay cho 40 con giảm theo đường thẳng từ 40 khi r = 0 xuống 0 khi r = 1. Các chấm: 32 ở 0,2, 24 ở 0,4, 16 ở 0,6, 8 ở 0,8."}
(a) Mỗi cặp có một con vào mỗi nhóm, và một đồng xu quyết định con nào. (b) Các bạn ghép cặp càng giống nhau thì càng cần ít con vật để có cùng độ chính xác.
:::

::: example ex:f11-08-forty-to-sixteen (Độ chính xác cho bốn mươi con chuột)
Kế hoạch có $n = 20$ con chuột trong mỗi nhóm. Lấy $r = 0.6$ cho chuột cùng lứa. Con số này là giả định, và một nhóm nghiên cứu thật sẽ tìm nó trong các nghiên cứu trước. Để có cùng độ chính xác cần $m = (1 - 0.6) \cdot 20 = 8$ con chuột trong mỗi nhóm, tức 16 con thay cho 40.
:::

::: check chk:f11-08-partner-sums
(a) Một kế hoạch cần 30 con vật độc lập trong mỗi nhóm. Với bạn ghép cặp và r = 0,5 thì cần bao nhiêu? (b) r = 0 nghĩa là gì, và khi đó ghép cặp bớt được bao nhiêu?
:::

::: simulation sim:f11-08-sample (Bốn mươi con chuột hay mười sáu) {sim=sample}
Chương trình `sample` lập kế hoạch cho một nghiên cứu với hai nhóm chuột tự đặt ra, trong đó một nhóm được điều trị. Khi mỗi nhóm có $n$ con chuột độc lập, phương sai của hiệu hai trung bình là $2v/n$. Ở đây $v$ là phương sai của một giá trị. Khi mỗi con chuột được điều trị có một con cùng lứa làm bạn ghép cặp ở nhóm kia, phương sai ấy là $2v(1 - r)/n$, với $r$ là tương quan giữa hai con cùng lứa. Với $r = 0.6$, một kế hoạch có 40 con chuột mỗi nhóm trở thành kế hoạch có 16 con. Với $r = 0$, 0,2, 0,4 và 0,8, kế hoạch cần 40, 32, 24 và 8 con. Qua 100 000 nghiên cứu tự đặt ra, phương sai lệch không quá 0,9 phần trăm so với công thức. Một nghiên cứu có quá ít chuột làm uổng phí tất cả số chuột ấy. Với 4, 8, 16 và 32 con chuột độc lập mỗi nhóm, nó tìm ra một hiệu ứng thật bằng một độ lệch chuẩn trong 22, 46, 78 và 98 trên 100 nghiên cứu. Khi ghép cặp với $r = 0.6$, các con số là 34, 77, 99 và hơn 99.

*Điều nó bỏ qua.* Không ai biết $r$ trước khi nghiên cứu, và với $r = 0$ việc ghép cặp không tiết kiệm được gì. Số cặp ít cũng có cái giá của nó, vì phép kiểm định phải ước lượng độ phân tán từ chính các cặp ấy. Theo công thức, 5 cặp chính xác bằng 12,5 con chuột độc lập mỗi nhóm. Nhưng 5 cặp tìm ra hiệu ứng trong 48 trên 100 nghiên cứu, còn 12 con chuột độc lập mỗi nhóm tìm ra nó trong 65. Cần 7 cặp để làm tốt bằng. Chương trình không thể quyết định một nghiên cứu có đáng để một con vật nào phải chết hay không.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F11/sample -r 0.8`. Theo công thức, bây giờ 8 cặp thay được 40 con chuột độc lập mỗi nhóm, còn phép kiểm định cần 10 cặp. Sau đó hãy chạy với `-effect 0.5`, một hiệu ứng chỉ lớn bằng một nửa. Trước khi xem kết quả, hãy nói khả năng 16 con chuột độc lập mỗi nhóm tìm ra hiệu ứng thay đổi thế nào.
:::

## Điều tám cặp không làm được

Mệnh đề chỉ nói về phương sai, không nói gì khác. Một phép kiểm định còn cần thêm một điều: nó phải học từ dữ liệu xem độ nhiễu lớn chừng nào. Hai nhóm hai mươi con cho nó biết điều đó với 38 bậc tự do (Tập F4, Chương 11), còn tám cặp chỉ với 7. Giả sử ánh đèn làm khối lượng thay đổi một độ lệch chuẩn, và phép kiểm định được phép báo động giả 5 lần trong 100. Khi đó xác suất tìm ra thay đổi là:

| Trong mỗi nhóm | Chuột độc lập | Bạn ghép cặp với r = 0,6 |
| --- | --- | --- |
| 4 | 22 trên 100 | 34 trên 100 |
| 8 | 46 trên 100 | 77 trên 100 |
| 10 | 56 trên 100 | 88 trên 100 |
| 20 | 87 trên 100 | hơn 99 trên 100 |

Tám cặp kém hai mươi với hai mươi một chút, còn mười cặp thì ngang bằng. Vậy câu trả lời trung thực cho dòng thứ hai của tờ đơn là tổng cộng hai mươi con chuột, không phải mười sáu.

Ghép cặp không phải lúc nào cũng giúp. Nếu hoá ra chuột cùng lứa hầu như không giống nhau, các cặp kém hai nhóm rời một chút, và cả cặp mất đi khi một trong hai con bị ốm. Sai lầm ngược lại là đưa cả một lứa vào *một* nhóm. Khi đó năm chị em chỉ có giá trị hơn một con chuột chút ít. Vì vậy một kế hoạch phải đếm số lứa [@valiquette2023].

## Quá ít thì không phải là nhân từ

Hãy nhìn hàng đầu tiên của bảng. Một nhóm yêu động vật và dùng bốn con chuột trong mỗi nhóm. Trong 78 trên 100 nghiên cứu như thế, bài báo viết "không thấy hiệu ứng nào", dù hiệu ứng có ở đó. Một nghiên cứu có quá ít động vật để trả lời câu hỏi của mình thì không tha được con vật nào. Nó lãng phí tất cả. *Giảm bớt nghĩa là con số nhỏ nhất mà vẫn trả lời được.*

Khi một nghiên cứu nhỏ có tìm ra điều gì, nó thường tìm ra một hiệu ứng quá lớn, vì chỉ một khác biệt lớn do may mắn mới qua được phép kiểm định. Katherine Button và các cộng sự viết về điều này năm 2013 trong bài "Power failure: why small sample size undermines the reliability of neuroscience" (Mất lực: vì sao cỡ mẫu nhỏ làm hại độ tin cậy của khoa học thần kinh) [@button2013].

::: check chk:f11-08-who-saved
Nhóm A dùng 6 con chuột trong khi cần 20. Nhóm B dùng 40 con trong khi cần 20. Mỗi nhóm đã dùng vô ích bao nhiêu con?
:::

Năm 2010 Kilkenny và các cộng sự in hướng dẫn ARRIVE, một danh sách những điều mà một bài báo về động vật phải nói: bao nhiêu con, vì sao chừng ấy, và con nào vào nhóm nào [@kilkenny2010]. Nó có giúp ích không? Kaitlyn Hair và các cộng sự đã thử chính danh sách ấy. Sự ngẫu nhiên chia 1 689 bản thảo gửi đến một tạp chí. Với một nửa, các tác giả phải điền vào danh sách. Cuối cùng *không* bài nào ở cả hai nhóm có đủ mọi điều. Xét từng điểm riêng, khoảng 37 trên 100 được đáp ứng khi không có danh sách và khoảng 40 khi có [@hair2019]. Năm 2020 các tác giả làm danh sách ngắn lại, với mười điểm được đặt lên đầu [@perciedusert2020].

Toán học không thể nói cho bạn rằng được phép dùng một con chuột. Nó nói rằng, nếu chuột được dùng, thì hai mươi con đáng lẽ có mặt trong nghiên cứu này không cần phải có mặt.
