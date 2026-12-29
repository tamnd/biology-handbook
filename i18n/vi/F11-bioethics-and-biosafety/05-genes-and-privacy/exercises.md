---
title: Bài tập
source: content/F11-bioethics-and-biosafety/05-genes-and-privacy/exercises.md
source_hash: "57a5cdd0"
translator: agent:f11-ch05
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Mọi con người và mọi dữ liệu ở đây đều là hư cấu, trừ khi có nguồn ghi bên cạnh. Một số bài yêu cầu bạn phán xét. Với những bài ấy không có một câu trả lời đúng duy nhất: một câu trả lời tốt được đo bằng lí lẽ, không bằng phía được chọn.

::: exercise exr:f11-05-words {level=1 kind=context}
Ghép mỗi câu với một trong các từ *không kèm tên*, *được mã hoá*, *bị tái định danh*, *mở*.

1. "Trên ống có một con số, và bác sĩ giữ tờ giấy nối các con số với các tên."
2. "Ai cũng tải được tệp ấy từ trên mạng."
3. "Chúng tôi đã cắt bỏ cột đầu tiên của bảng."
4. "Một người đọc đã tìm ra số 17 là ai."
:::

::: exercise exr:f11-05-eight-markers {level=1 kind=computation}
Tấm thẻ của bạn trong bài thực hành có tám chỉ thị với hai dạng phổ biến như nhau.

1. Xác suất để một người lạ trùng với nó ở cả tám chỉ thị là bao nhiêu? Hãy viết dưới dạng "1 trên".
2. Xác suất ấy là bao nhiêu với một người anh chị em ruột, và người ấy dễ trùng hơn bao nhiêu lần?
:::

::: exercise exr:f11-05-who-is-in-the-dots {level=1 kind=derivation}
Hương làm xét nghiệm. Hãy đếm số bước và số tổ tiên chung, rồi cho biết phần chung trung bình với cháu trai (con của con) của Hương, người em trai cùng cha khác mẹ, cháu gái (con của anh trai), và con của một người anh em họ đời thứ nhất.
:::

::: exercise exr:f11-05-promise-fifty {level=1 kind=computation}
Một nơi giữ dữ liệu mỗi năm có xác suất 2 trên 100 gặp chuyện không hay, và các năm độc lập với nhau. Xác suất để không có chuyện gì xảy ra trong 50 năm là bao nhiêu?
:::

::: exercise exr:f11-05-twelve-people {level=2 kind=data}
Một nghiên cứu nhỏ có mười hai người tham gia.

| Giới tính | Năm sinh và công việc |
| --- | --- |
| nữ | 1961 giáo viên, 1961 nông dân, 1962 nông dân, 1975 y tá, 1978 nông dân, 1990 giáo viên, 1990 giáo viên |
| nam | 1961 giáo viên, 1975 nông dân, 1975 nông dân, 1978 y tá, 1978 nông dân |

1. Bao nhiêu người là người duy nhất có giới tính và năm sinh của mình?
2. Bao nhiêu người là duy nhất khi chỉ cho biết giới tính và thập niên sinh?
3. Bao nhiêu người là duy nhất với giới tính, thập niên sinh và công việc?
4. Bạn sẽ bỏ thông tin nào trước khi in bảng, và nghiên cứu mất điều gì?
:::

::: exercise exr:f11-05-rare-form {level=2 kind=derivation}
Một chỉ thị có hai dạng với tỉ lệ $p$ và $q = 1 - p$, và quần thể ngẫu phối.

1. Chứng tỏ rằng hai người lạ trùng nhau với xác suất $m = p^4 + 4p^2q^2 + q^4$.
2. Tính $m$ khi $p = 0.5$ và khi $p = 0.9$.
3. Cần bao nhiêu chỉ thị với $p = 0.9$ để làm được việc của ba mươi chỉ thị với $p = 0.5$?
:::

::: exercise exr:f11-05-fifteen-in-the-list {level=2 kind=computation}
Một danh sách có 65 493 người, như ở Arizona, và mỗi người được mô tả bằng 15 chỉ thị có hai dạng phổ biến như nhau.

1. Bạn kì vọng có bao nhiêu cặp người lạ trùng nhau ở cả 15 chỉ thị? Và ở 30?
2. Một tờ báo viết: "Hàng trăm cặp trong danh sách giống hệt nhau, vậy phương pháp này vô giá trị." Bạn trả lời thế nào?
:::

::: exercise exr:f11-05-village-of-eight-thousand {level=2 kind=estimation}
Một ngôi làng có 8 000 người.

1. Không dùng máy tính, hãy ước lượng cần bao nhiêu chỉ thị để bạn kì vọng có ít hơn một người lạ trong làng trùng với mình. Ba chỉ thị để lại khoảng 1 trên 19.
2. Vì sao câu trả lời thật cho một ngôi làng lớn hơn so với 8 000 người lạ từ khắp thế giới?
:::

::: exercise exr:f11-05-three-million {level=2 kind=computation}
Một dấu vết được so với một cơ sở dữ liệu, và có một người trùng. Xác suất để một người lạ trùng là 1 trên 1 000 000. Vùng ấy có 3 000 000 người lớn, và một người trong số họ đã để lại dấu vết.

1. Bạn kì vọng có bao nhiêu người lạ trong vùng cũng trùng?
2. Không biết thêm điều gì khác. Xác suất để người được tìm ra là nguồn của dấu vết vào khoảng bao nhiêu?
3. Phòng xét nghiệm nhầm lẫn mẫu trong 1 trên 5 000 xét nghiệm, một con số hư cấu. Toà án nên nghe con số nào trước, và vì sao?
:::

::: exercise exr:f11-05-five-who-know {level=2 kind=computation}
Trong @ex:f11-05-insurance-pool, 5 trong 20 người mang gene bị thay đổi nay biết kết quả của mình, và mỗi người trong 5 người này mua năm suất. Những người khác đều mua một suất. Giá của một suất là bao nhiêu? Một nghị viện phải tìm hiểu sự kiện nào trước khi quyết định?
:::

::: exercise exr:f11-05-court-first {level=2 kind=context}
*Phán xét.* Một nghị viện bàn về một câu: "Cảnh sát chỉ được tìm trong một cơ sở dữ liệu xét nghiệm gia đình khi một toà án đã cho phép riêng cho vụ này."

Hãy viết lập luận hay nhất cho câu ấy và lập luận hay nhất chống lại nó, mỗi bên bốn câu. Rồi quyết định, và nêu một sự kiện có thể làm bạn đổi ý.
:::

::: exercise exr:f11-05-brother-says-no {level=2 kind=context}
*Phán xét.* Minh định đưa một hệ gene đầy đủ lên mạng, kèm tên, để giúp nghiên cứu. Em trai của Minh xin đừng làm vậy: anh có hai con nhỏ và lo cho bảo hiểm của chúng.

Người em có quyền nói không, có quyền được hỏi, hay không có quyền nào? Hãy nêu lí lẽ, trả lời lí do mạnh nhất của phía kia, và nêu một sự kiện mà bạn không biết.
:::

::: exercise exr:f11-05-missing-person {level=3 kind=context}
*Phán xét.* Một trường đại học giữ các mẫu máu của 4 000 người. Tờ phiếu viết: "Mẫu của bạn được dùng cho nghiên cứu về tim." Cảnh sát xin tìm trong các mẫu ấy. Họ hi vọng trả lại tên cho một người được tìm thấy đã chết nhiều năm trước, mà gia đình có thể vẫn đang chờ. Không có nghi phạm nào, và không biết có tội ác nào.

Hãy viết câu trả lời của trường đại học trên một trang: người tham gia đã được nói gì, ai được lợi và ai có thể mất, phải hỏi luật điều gì, và quyết định cùng lí lẽ của nó. Rồi viết câu trả lời mà một đồng nghiệp có quyết định ngược lại sẽ đưa ra.
:::

::: exercise exr:f11-05-build-in-stones {level=3 kind=context}
*Phán xét.* Một người đàn ông 50 tuổi mang một thay đổi gene có nguy cơ cao gây ung thư ruột. Khám định kì tìm ra bệnh ung thư này từ sớm. Em trai ông mang thay đổi ấy với xác suất 1/2. Hai người không nói chuyện với nhau, và ông đã nói ba lần: "Đừng lôi nó vào chuyện này."

1. Hãy vẽ cả hai lập luận bằng những viên đá, như trong @fig:f11-05-tell-or-keep. Viên đá nào ở đây khác đi, và nó có làm thay đổi sức nặng không?
2. Hãy quyết định, và viết ra nhóm điều trị phải làm gì vào sáng hôm sau.
:::

::: exercise exr:f11-05-siblings-by-hand {level=3 kind=derivation}
Chứng tỏ rằng anh chị em ruột trùng nhau ở một chỉ thị có hai dạng phổ biến như nhau với xác suất 19/32. Rồi tính xem cần bao nhiêu chỉ thị để một người anh chị em ruột trùng với bạn ở tất cả các chỉ thị ấy với xác suất dưới 1 trên 1 000.
:::
