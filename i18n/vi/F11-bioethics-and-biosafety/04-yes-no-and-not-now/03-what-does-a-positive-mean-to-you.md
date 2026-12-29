---
title: Dương tính có nghĩa gì với bạn?
source: content/F11-bioethics-and-biosafety/04-yes-no-and-not-now/03-what-does-a-positive-mean-to-you.md
source_hash: "c1ba9d81"
translator: agent:f11-ch04
reviewed_by: ""
---

Ở Đức, 1 577 người có bảo hiểm y tế nhận được một lá thư về xét nghiệm sàng lọc ung thư ruột. Anke Steckelberg và các cộng sự đã rút thăm xem ai nhận bản nào. Một nửa nhận tờ rơi chính thức. Nửa kia nhận một tập sách nhỏ nêu lợi ích và tác hại có thể có bằng số người. Sau đó, 59,6 trong 100 người nhận các con số có hiểu biết tốt, so với 16,2 trong 100 người nhận tờ rơi [@steckelberg2011].

Xét nghiệm sàng lọc dành cho người thấy mình khoẻ mạnh. Không xét nghiệm nào như thế là hoàn hảo, nên một kết quả "dương tính" có thể đúng hoặc sai. Ai mở lá thư ra cũng có một câu hỏi: khả năng tôi mắc bệnh là bao nhiêu?

## Mười ba lá thư

Lấy một bệnh hư cấu và một xét nghiệm hư cấu. Trong 100 người có 1 người mắc bệnh. Xét nghiệm tìm ra 90 trong 100 người mắc: *độ nhạy* của nó là 90 phần trăm. Nó trả lời đúng cho 95 trong 100 người không mắc: *độ đặc hiệu* của nó là 95 phần trăm.

::: example ex:f11-04-ten-thousand (Mười nghìn lá thư)
*Đọc đề.* Ta đếm người, không đếm phần trăm. Hãy hình dung 10 000 người làm xét nghiệm.

*Mắc bệnh.* $10000 \times 0.01 = 100$ người. Xét nghiệm tìm ra $100 \times 0.9 = 90$ người trong số họ và bỏ sót 10 người.

*Không mắc bệnh.* Có 9 900 người. Xét nghiệm báo dương tính cho 5 trong 100 người: $9900 \times 0.05 = 495$ người.

*Thư dương tính.* $90 + 495 = 585$ lá thư ghi "dương tính", và 90 người trong số này mắc bệnh. Vậy
$$ \frac{90}{585} = \frac{2}{13} \approx 0.15. $$
*Nói bằng lời.* Trong 13 người có thư dương tính, 2 người mắc bệnh và 11 người không.

*Kiểm tra.* 9 415 lá thư còn lại ghi "âm tính", và 10 người trong số này mắc bệnh. Tức là khoảng 1 trong 940 người.
:::

Bạn có đoán 90 hay 95 phần trăm không? Nhóm khoẻ mạnh đông gấp 99 lần nhóm mắc bệnh. Một sai sót nhỏ trong một nhóm khổng lồ sinh ra nhiều thư hơn một kết quả tốt trong một nhóm tí hon.

Các Tập B1, F7 và F4 dùng cùng phép tính này cho một que thử nhanh, cho một kháng thể và cho các báo động giả giữa nhiều thí nghiệm. Ở đây, một con người phải hiểu nó thì tiếng "có" với xét nghiệm mới có nhiều ý nghĩa.

::: proposition prop:f11-04-true-among-found (Nhiều người mắc hơn, nhiều thư đúng hơn)
Cho một xét nghiệm có độ nhạy $s$ và độ đặc hiệu $c$, như nhau với mọi người, với $0 < s \le 1$ và $0 \le c < 1$. Gọi $p$ là tỉ lệ người mắc, với $0 \le p \le 1$. Khi đó tỉ lệ dương tính thật trong tất cả các kết quả dương tính là
$$ v(p) = \frac{s\,p}{s\,p + (1 - c)(1 - p)}, $$
và $v$ tăng nghiêm ngặt từ $v(0) = 0$ đến $v(1) = 1$ khi $p$ tăng từ $0$ đến $1$.
:::

Nói bằng lời: cùng một xét nghiệm cho ra những lá thư đáng tin hơn ở nơi có nhiều người bệnh hơn.

::: proof prop:f11-04-true-among-found
Lấy $N$ người. Số người mắc là $Np$, và xét nghiệm tìm ra $Nsp$ người trong số họ. Những người còn lại là $N(1 - p)$, và $N(1 - c)(1 - p)$ người trong số họ nhận kết quả dương tính giả. Tổng số dương tính là tổng của hai số này, và $N$ triệt tiêu trong phân số. Đó chính là công thức.

Với $p = 0$, mẫu số là $1 - c > 0$, nên $v(0) = 0$. Với $p > 0$, số hạng $sp$ dương và số hạng kia không âm, nên $v(p) > 0$. Với $p = 1$, số hạng thứ hai bằng không, và $v(1) = 1$.

Bây giờ lấy $p > 0$ và chia cả tử số lẫn mẫu số cho $sp$:
$$ v(p) = \frac{1}{1 + \dfrac{1 - c}{s}\left(\dfrac{1}{p} - 1\right)}. $$
Khi $p$ tăng, $1/p$ giảm. Thừa số $(1 - c)/s$ dương và không đổi. Vì thế mẫu số giảm nghiêm ngặt, và phân số tăng nghiêm ngặt. Cùng với $v(0) = 0 < v(p)$, điều này đúng trên cả khoảng từ $0$ đến $1$.
:::

Máy tính có thể kiểm tra phép đếm này. Nó không thể kiểm tra xem một lá thư có công bằng không. Một việc có đúng đắn hay không, đó không phải là một định lí. @fig:f11-04-thirteen-letters cho thấy cả hai.

::: figure fig:f11-04-thirteen-letters {fig=f11-04-thirteen-letters width=1 alt="Phần a: mười ba phong bì xếp thành các hàng năm, năm và ba. Hai phong bì tô đầy: có bệnh. Mười một phong bì trống: không có bệnh. Phần b: một đường cong đi lên từ không, lúc đầu dốc rồi thoải dần. Trục ngang: tỉ lệ người có bệnh, từ 0 đến 50 phần trăm. Trục đứng: tỉ lệ thư dương tính đúng, từ 0 đến 100 phần trăm. Ba điểm được đánh dấu: 1 phần trăm cho 15, 10 phần trăm cho 67, và 50 phần trăm cho 95."}
(a) Mười ba người mở một lá thư ghi "dương tính". (b) Cùng xét nghiệm ấy trong những nhóm ngày càng có nhiều người bệnh, theo công thức của mệnh đề. Các con số là tự đặt.
:::

Hãy đi theo đường cong. Trong một nhóm có 10 trên 100 người mắc bệnh, tỉ lệ thư đúng là $0.09/(0.09 + 0.045) = 2/3$. Ở nơi một nửa số người mắc bệnh, tỉ lệ ấy khoảng 95 phần trăm. Vậy "xét nghiệm tốt đến đâu?" chỉ là một nửa câu hỏi. Nửa kia là "ai làm xét nghiệm?" Tỉ lệ người đang mắc bệnh, tức [[prevalence>|tỉ lệ hiện mắc]], sẽ trở lại bên giường bệnh trong Tập H4.

::: simulation sim:f11-04-screen (Bao nhiêu kết quả dương tính là đúng?) {sim=screen}
Chương trình `screen` cho 100 000 người tự đặt ra làm một xét nghiệm, trong đó cứ 100 người có 1 người mắc bệnh. Xét nghiệm tìm ra 90 trong 100 người mắc bệnh và cho kết quả âm tính ở 95 trong 100 người còn lại. Số người dự kiến là 900 dương tính thật, 4 950 dương tính giả, 100 người mắc bệnh bị bỏ sót và 94 050 âm tính đúng. Vậy tỉ lệ kết quả đúng trong số dương tính chính xác là $2/13$, khoảng 15 trong 100. Trong một lần chạy, con số là 883 trong 5 791. Cùng một xét nghiệm cho tỉ lệ khác ở những nhóm người khác. Khi 0,1 trong 100 người mắc bệnh, 1,8 trong 100 kết quả dương tính là đúng. Với 10 trong 100 người, tỉ lệ là 66,7, và với 50 trong 100 người là 94,7.

*Điều nó bỏ qua.* Xét nghiệm tốt như nhau với mọi người, và hai con số của nó là tự đặt ra. Chương trình không biết một báo động giả khiến một người phải chịu điều gì, hay một câu trả lời sớm giúp được gì cho họ. Nó không thể quyết định có nên đưa ra một xét nghiệm hay không, hay một người nên chọn thế nào.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F11/screen -second`. Bây giờ mỗi người có kết quả dương tính làm thêm xét nghiệm thứ hai, và 76,6 trong 100 người dương tính cả hai lần là người mắc bệnh. Nhưng 190 người mắc bệnh bị bỏ sót chứ không phải 100. Chương trình coi hai xét nghiệm là độc lập. Hai xét nghiệm thật thường không độc lập, vì nguyên nhân của sai sót thứ nhất cũng có thể gây ra sai sót thứ hai. Khi đó xét nghiệm thứ hai cho biết ít hơn.
:::

## Một lá thư công bằng nói gì

Những người nhận các con số có tránh xét nghiệm không? Ở Đức thì không: 72,4 phần trăm đã làm hoặc định làm, và trong nhóm kia là 72,9 phần trăm. Trong một thử nghiệm ở Úc thì có: 59 phần trăm làm xét nghiệm, so với 75 [@smith2010aid]. Ở cả hai nước, trong nhóm này có nhiều người hơn đạt được một *lựa chọn có hiểu biết*, tức là biết rõ và làm đúng với cách nhìn của mình về xét nghiệm. Ở Đức là 44,0 phần trăm so với 12,8 [@steckelberg2011].

Một lá thư công bằng không nói "hãy đến", cũng không nói "đừng đến". Nó đưa ra số đếm, luôn trên cùng một tổng số:

1. bao nhiêu trong 1 000 người như bạn mắc bệnh;
2. bao nhiêu người nhận thư dương tính, bao nhiêu trong số đó mắc bệnh, và bao nhiêu người bệnh bị bỏ sót;
3. sau một lá thư dương tính thì có việc gì, và việc ấy có thể gây gì cho bạn;
4. bao nhiêu người sống lâu hơn hoặc khoẻ hơn nhờ xét nghiệm, và bao nhiêu người bị hại;
5. rằng bạn có thể nói không, và sẽ không ai đối xử với bạn tệ hơn vì thế.

Ngành y tế được phép thúc giục mạnh đến đâu? Đây là câu hỏi còn bỏ ngỏ. Năm 2010, một bài xã luận của Bekker trên một tạp chí y học lo rằng thêm thông tin có thể gây hại khi người ta đã biết xét nghiệm cứu được mạng người; chúng tôi biết bài này qua bài báo của nhóm Đức [@steckelberg2011]. Lí do mạnh nhất của phía này là kết quả ở Úc: trong số những người không đến, có người có thể chết vì một căn bệnh lẽ ra tìm ra được. Vấn đề khó nhất của phía này là người đọc không thấy được sự kiện nào đã bị bỏ ra ngoài. Steckelberg và các cộng sự cho rằng một lời mời nên cung cấp thông tin, không nên thuyết phục. Lí do mạnh nhất của họ là một người khoẻ mạnh đang được mời nhận một nguy cơ nhỏ, và chỉ chính người ấy mới cân nhắc được nguy cơ đó. Vấn đề khó nhất của họ là ngay cả với bản viết tốt hơn, quá nửa số người vẫn chưa đạt đến một lựa chọn có hiểu biết. Các sự kiện mới có thể cho biết một xét nghiệm cứu được bao nhiêu mạng người. Thúc giục mạnh đến đâu là một câu hỏi về giá trị.

Sách này không khuyên làm hay không làm bất cứ xét nghiệm nào. Bác sĩ hoặc y tá có thể nói cho bạn năm điểm ấy trong trường hợp của riêng bạn.

::: check chk:f11-04-other-half
Một người bạn nói: "Xét nghiệm chắc đến 90 phần trăm, nên kết quả dương tính của tôi chắc đến 90 phần trăm." Hãy trả lời bằng hai câu, đếm người chứ không dùng phần trăm.
:::

::: check chk:f11-04-rarer
Cùng xét nghiệm ấy được dùng cho một bệnh có ở 1 trong 1 000 người. Không cần tính: tỉ lệ thư đúng cao hơn hay thấp hơn 2 trên 13? Câu nào của mệnh đề cho bạn biết?
:::
