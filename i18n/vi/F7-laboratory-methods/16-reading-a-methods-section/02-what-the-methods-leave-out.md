---
title: Những gì phương pháp bỏ sót
source: content/F7-laboratory-methods/16-reading-a-methods-section/02-what-the-methods-leave-out.md
source_hash: "19f3d491"
translator: agent:f7-ch16
reviewed_by: ""
---

Một phần phương pháp là lời hứa rằng công việc có thể làm lại được. Hãy đọc kĩ vài phần như vậy và bạn sẽ thấy cùng những khoảng trống, bài này qua bài khác. Các khoảng trống hiếm khi bị giấu. Chúng là những điều hiển nhiên với tác giả nên không được nói ra. Một danh sách về chúng tự lớn lên khi bạn đọc, và bạn mang nó sang bài tiếp theo.

## Kháng thể nào? Dòng tế bào nào?

Hãy bắt đầu từ vật liệu. "Chúng tôi dùng một kháng thể chống protein X" nêu một mong muốn, không phải một vật. Thường có nhiều kháng thể chống một protein, từ nhiều nơi bán, và chúng không hành xử như nhau. "Tế bào là MCF10A" nêu tên một dòng, nhưng không nói chai nào, cũng không nói có ai kiểm rằng nó vẫn là dòng ấy hay không. Ở Chương 3 bạn đã gặp chuyện một dòng có thể là dòng sai suốt nhiều năm.

Nicole Vasilevsky và cộng sự lấy 238 bài báo và hỏi một câu đơn giản về mỗi vật liệu trong đó: từ những gì bài báo nói, người đọc có lấy được đúng vật ấy không? [@vasilevsky2013] @fig:f7-16-what-is-identifiable cho thấy câu trả lời theo từng loại.

::: figure fig:f7-16-what-is-identifiable {fig=f7-16-what-is-identifiable width=1 alt="Một biểu đồ cột. Với mỗi loại vật liệu, phần mà người đọc có thể định danh chắc chắn: cấu trúc DNA 25 phần trăm, dòng tế bào 43, kháng thể 44, sinh vật 77, thuốc thử knockdown 83. Một đường đứt nét đánh dấu toàn thể ở 54 phần trăm. Số đếm của Vasilevsky và cộng sự."}
Phần vật liệu mà người đọc có thể định danh chắc chắn, theo từng loại, như Vasilevsky và cộng sự báo cáo. Gộp mọi loại: khoảng 54 phần trăm.
:::

Gộp mọi loại, hơn một nửa một chút định danh được, nên dưới một nửa một chút thì không. Cấu trúc DNA tệ nhất, khoảng một phần tư. Kháng thể và dòng tế bào, hai thứ mà một blot dựa vào, được gọi tên chưa đến một nửa số lần, gần 44 và 43 phần trăm. Với kháng thể, chỉ khoảng một phần tư có kèm số catalô.

Bài báo này còn dạy một bài học nhỏ hơn, về chuyện đọc. Phần tóm tắt và bảng số liệu của nó mâu thuẫn nhau. Bảng đếm khoảng 54 phần trăm vật liệu là định danh được. Một câu trong phần tóm tắt nói khoảng 54 phần trăm không định danh được. Hai câu không thể cùng đúng, và bảng chi tiết mới là cái đáng tin. Người đọc lấy một con số duy nhất từ phần tóm tắt có thể hiểu ngược con số ấy. Cách chữa là điều chương này cứ nhắc lại: hãy tới bảng và tự đếm lấy.

## Một mã định danh cho mỗi vật

Cách chữa cho một vật liệu không tên là một cái tên không thể nhầm.

::: definition def:f7-16-rrid (Mã định danh tài nguyên nghiên cứu) {lean="none: a term of laboratory practice"}
**Mã định danh tài nguyên nghiên cứu**, hay RRID, là một nhãn ngắn chỉ tới đúng một vật liệu trong một catalô công khai: một kháng thể, một dòng tế bào, một sinh vật hay một công cụ phần mềm. Nó được viết là các chữ "RRID", một dấu hai chấm và một mã tra cứu, như mục của một dòng tế bào trong một sổ đăng kí công khai. Hai bài báo trích cùng một RRID đã dùng những vật liệu mà người đọc kiểm được là giống nhau.
:::

Anita Bandrowski và cộng sự chạy một thử nghiệm trong đó vài tạp chí yêu cầu tác giả thêm những mã định danh như vậy vào phần phương pháp [@bandrowski2015]. Trước yêu cầu, chỉ khoảng một nửa đến ba phần năm vật liệu chính ghim được. Sau khi biên tập viên yêu cầu mã định danh lúc nộp bài, phần ấy tăng lên bốn phần năm trở lên. Vật liệu không đổi. Cách báo cáo mới đổi.

## Danh sách tự lớn lên

Đây là một danh sách ngắn để giơ lên trước một phần phương pháp. Nó không phải một quy tắc để cho bài đỗ hay trượt. Nó là một tập câu hỏi mà câu trả lời làm đổi mức bạn tin kết quả đến đâu.

- Kháng thể nào, theo nơi bán và catalô hay RRID? Đã có bằng chứng nó trúng đúng protein chưa?
- [[cell-line|Dòng tế bào]] nào, và danh tính của nó đã được kiểm chưa? (Chương 3.)
- Bao nhiêu lần lặp *sinh học*, từ các mẻ cấy hay con vật riêng rẽ, không chỉ các giếng riêng?
- Chính đối chứng nạp mẫu có đáp lại cách xử lí không? (Chương 2.)
- Hình "tiêu biểu" được chọn thế nào, và trong bao nhiêu hình?
- Phép thống kê nào, và trên bao nhiêu đơn vị?
- Dữ liệu và các ảnh chưa cắt ở đâu?

Người đọc nói được câu nào trong số này bài báo trả lời, và câu nào nó bỏ sót, là đã đọc phần phương pháp của nó. Các mục sau cho thấy làm gì với các khoảng trống: đọc kĩ tấm ảnh của một blot, và, khi thiếu một điều bạn cần, hãy viết thư xin nó.

::: check chk:f7-16-nameless
Một phần phương pháp viết: "Tế bào được xử lí bằng một chất ức chế protein X và so với tế bào không xử lí. Các kháng thể lấy từ nguồn thương mại." Hãy nêu hai điều người đọc không kiểm được, và mã định danh sẽ buộc chặt các vật liệu.
:::
