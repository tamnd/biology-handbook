---
title: Nhiều người cùng tìm ra một lúc
source: content/F9-history-of-biology/14-how-to-do-history/04-found-by-many-at-once.md
source_hash: "1061a276"
translator: agent:f9-ch14
reviewed_by: ""
---

Tuần cuối tháng 5 năm 1970, Howard Temin, ở Madison, bang Wisconsin, có một bài nói chuyện ở Houston. Ông và Satoshi Mizutani đã tìm thấy một thứ mà theo ý kiến chung thì không thể có. Ông về nhà chưa lâu thì điện thoại reo. Đó là David Baltimore, ở một trường đại học gần Boston. Baltimore cũng có kết quả ấy, và bài của ông đã gửi đến tạp chí *Nature* rồi [@coffin2021].

*Câu hỏi* đằng sau cả hai bài là về một virus của gà và một virus của chuột, đều gây ung thư. Gene của chúng là RNA. Làm sao một virus như thế thay đổi được một tế bào vĩnh viễn? Đã nhiều năm Temin cho rằng virus tạo ra một bản sao DNA của chính nó. Phần lớn đồng nghiệp không tin, và họ có lí do. Theo tất cả những gì người ta từng thấy, thông tin đi từ DNA sang RNA, còn bằng chứng của ông thì gián tiếp. *Bằng chứng* mới thì trực tiếp. Bên trong các hạt virus có một enzyme dựng DNA theo khuôn RNA. Một biên tập viên của *Nature* đặt cho nó cái tên enzyme phiên mã ngược.

*Ai đã làm việc ấy?* Ở Madison, chính Mizutani, một nhà nghiên cứu trẻ trong nhóm của Temin, đã tìm enzyme ấy trong các hạt virus. Baltimore thì dựa được vào việc làm chung với Alice Huang, người đã tìm ra một enzyme khác gói sẵn trong một virus khác. *Kết quả là gì?* Một công cụ mà các phòng thí nghiệm dùng hằng ngày, và một đích đầu tiên cho thuốc chống các virus loại này. Giải Nobel năm 1975 thuộc về Temin, Baltimore và Renato Dulbecco. Trong số đó không có Mizutani.

Người kể lại chuyện này là John Coffin, năm 1970 là sinh viên trong nhóm của Temin, và ông viết nó ra năm mươi năm sau [@coffin2021]. @fig:f9-14-june-1970 cho biết các ngày.

::: figure fig:f9-14-june-1970 {fig=f9-14-june-1970 width=1 alt="Một trục thời gian theo tỉ lệ từ 20 tháng 5 đến 30 tháng 6 năm 1970. Thanh từ 22 đến 29 tháng 5: Houston, Temin nói. Thanh từ 4 đến 9 tháng 6: Cold Spring Harbor, Baltimore nói. Chấm ở 15 tháng 6: bài của Temin đến tạp chí. Chấm được tô màu ở 27 tháng 6, 12 ngày sau: hai bài cùng được in."}
Hai nhóm và năm tuần, từ tháng 5 đến tháng 6 năm 1970, theo @coffin2021. Mỗi thanh là một hội nghị kéo dài nhiều ngày, và mỗi chấm là một ngày.
:::

*Nature* giữ bài của Baltimore lại cho đến khi bài kia tới ngày 15 tháng 6, rồi in cả hai cạnh nhau mười hai ngày sau. Vậy ai là người đầu tiên? Tính theo bài nói chuyện thì là Temin. Tính theo ngày bài đến tạp chí thì là Baltimore. Tính theo trang in thì không ai cả. "Đầu tiên" có thể có ba nghĩa, và mỗi nghĩa cần một nguồn riêng.

## Một danh sách 148 mục

::: definition def:f9-14-multiple-discovery (Phát hiện trùng nhau) {lean="none: a pattern in history"}
Một **phát hiện trùng nhau** là một kết quả mà hai hay nhiều người đạt tới mà không biết việc của nhau.
:::

Năm 1922 William Ogburn và Dorothy Thomas in một danh sách 148 phát minh và khám phá đã được làm ra hơn một lần [@ogburn1922]. Số 131 là chọn lọc tự nhiên, với Darwin và Wallace, cùng năm 1858. Số 132 là các quy luật di truyền, với Mendel năm 1865 và De Vries, Correns, Tschermak năm 1900.

Các tác giả nghĩ rằng một khám phá đến khi các phần của nó đã nằm sẵn. Năm 1970 đúng là như vậy: virus tinh sạch, một phép thử cho các enzyme tạo ra DNA, và một ví dụ về enzyme nằm trong hạt virus.

Nhưng danh sách ấy được lập ra bằng cách đi tìm những thứ trùng nhau. Những kết quả chỉ một người tìm ra thì không có trong đó, nên nó không thể cho biết chuyện trùng nhau thường đến đâu. Mục về di truyền cho thấy cái bẫy thứ hai. Bài của Mendel đã nằm trong các thư viện 34 năm khi người ta tìm lại nó. Đó không phải là một cuộc đua, mà là một sự im lặng đã chấm dứt.

## Ai về đầu?

Hãy nghĩ đến cuộc đua đơn giản nhất. Vài nhóm ngang sức cùng làm một câu hỏi, và không nhóm nào biết về các nhóm kia. Một nhóm cho trước về đầu bao nhiêu lần?

::: proposition prop:f9-14-each-first-equally-often (Ai cũng về đầu nhiều như nhau)
Cho $n$ người làm việc, $n \ge 1$, cùng tìm một lúc. Thời gian của họ độc lập và có chung một phân phối, và hai thời gian bằng nhau có xác suất 0. Khi đó mỗi người về đầu với xác suất $1/n$.
:::

::: proof
Gọi $T_1, \ldots, T_n$ là các thời gian. Chúng độc lập và có cùng phân phối. Vì thế danh sách các thời gian giữ nguyên phân phối khi hai người đổi chỗ cho nhau. Hãy đổi người 1 với người $k$. Biến cố "người 1 về đầu" biến thành biến cố "người $k$ về đầu", và xác suất của nó không đổi. Vậy cả $n$ người có chung một xác suất $p$ để về đầu.

Với xác suất 1 không có hai thời gian nào bằng nhau, nên có đúng một người về đầu. $n$ biến cố ấy loại trừ lẫn nhau, và gộp lại chúng có xác suất 1. Do đó $np = 1$, và $p = 1/n$.
:::

@fig:f9-14-three-workers cho thấy điều ấy với ba người, bằng cách đếm.

::: figure fig:f9-14-three-workers {fig=f9-14-three-workers width=0.9 alt="Sáu thứ tự của những người A, B và C: ABC, ACB, BAC, BCA, CAB, CBA. Các vị trí thứ nhất nằm trong một khung. A đứng thứ nhất ở hai hàng, được tô màu."}
Ba người ngang sức có thể về đích theo sáu thứ tự, và cả sáu có khả năng như nhau. A về đầu trong hai trên sáu thứ tự, tức là một phần ba.
:::

Mệnh đề chỉ cần những người ấy ngang sức. Đó cũng là giới hạn của nó. Các nhóm trong đời thật khác nhau về tiền, về dụng cụ, và về số giờ mà một người rảnh khỏi việc khác. Nếu bạn thấy một nhóm người về đầu ít hơn $1/n$ nhiều, thì giả thiết "ngang sức" đã sai ở đâu đó, và câu hỏi đáng hỏi là sai ở đâu.

## Bao lâu nữa thì đến người thứ hai?

Bây giờ hãy lấy phân phối đơn giản nhất cho các thời gian: trong mỗi năm làm việc, một nhóm có cùng một xác suất nhỏ để tìm ra câu trả lời, dù đã tìm bao lâu rồi. Cho một nhóm trung bình cần 10 năm. Năm nhóm như thế gộp lại có xác suất gấp năm lần trong mỗi năm, nên kết quả đầu tiên trung bình đến sau $10/5 = 2$ năm. Từ lúc ấy bốn nhóm tiếp tục tìm, nếu không ai báo cho họ, và kết quả kế tiếp trung bình đến sau $10/4 = 2.5$ năm nữa.

Đây là câu trả lời cho câu hỏi thứ nhất ở phần mở đầu. Khi khoa học còn đi bằng tàu thuỷ, hai năm rưỡi đủ ngắn để nhóm thứ hai làm xong một cách ngay tình. Với 20 nhóm ngang sức, kết quả thứ hai theo sau kết quả thứ nhất $10/19$ năm, chừng sáu tháng. Càng nhiều người đứng trước một câu hỏi thì càng hay có hai người cùng đứng ở đó.

::: simulation sim:f9-14-priority (Năm người giỏi như nhau, một câu trả lời) {sim=priority}
Chương trình `priority` cho năm người cùng tìm một câu trả lời. Họ bắt đầu cùng một ngày và giỏi như nhau. Mỗi người cần một thời gian ngẫu nhiên, trung bình 10 năm, và năm nào cũng có cùng khả năng tìm ra câu trả lời. Mọi con số này đều là tự đặt ra. Chương trình chạy cuộc tìm kiếm 10 000 lần. Người số 1 về đầu 2 029 lần, những người còn lại về đầu 2 000, 1 982, 1 991 và 1 998 lần. Vậy mỗi người về đầu khoảng 1 trong 5 lần, đúng như mệnh đề đã nói. Trung bình người đầu tiên có câu trả lời sau 2,0 năm, và người thứ hai có sau đó 2,5 năm. Trong 100 lần chạy có 33 lần người thứ hai chỉ đến sau người đầu tiên chưa đầy một năm. Vậy trong mỗi lần chạy đều có một người thắng, và một cuốn sách có thể ca ngợi người ấy là giỏi nhất trong năm người. Chương trình thì biết năm người ngang nhau. Nó ghi các bảng vào `sims/F9/priority/out/`.

*Điều nó bỏ qua.* Những người nghiên cứu thật đọc cùng những bài báo, dùng chung dụng cụ và người giúp việc, và không có tiền bạc và thời gian như nhau. Chương trình chỉ biết một cách về đầu, đó là có câu trả lời. Trong lịch sử, một người có thể tìm ra trước mà in sau, hoặc in ở nơi ít người đọc.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F9/priority -fast 2`. Bây giờ người số 1 nhanh gấp đôi mỗi người kia. Trước khi xem kết quả, hãy đoán người số 1 về đầu bao nhiêu lần. Câu trả lời là 33,7 trong 100 lần, nên phần lớn các lần chạy người khác thắng. Sau đó hãy chạy với `-workers 20` và xem người thứ hai đến sát người đầu tiên đến mức nào.
:::

Vậy một phát hiện trùng nhau không phải là dấu hiệu của trộm cắp. Phép tính không thể cho bạn biết chuyện gì đã xảy ra trong một trường hợp cụ thể. Muốn biết thì cần thư từ và ngày tháng, như ở Chương 5.
