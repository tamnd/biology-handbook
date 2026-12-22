---
title: Tế bào chết đi, và tế bào không dừng lại
source: content/C1-cell-biology/15-cells-that-die-and-cells-that-do-not-stop/index.md
source_hash: bad8a1ac
translator: agent:vi-c1-15
reviewed_by: ""
---

::: figure fig:opening-hand {fig=c1-15-opening-hand width=1 alt="Ba khung của một bàn tay đang hình thành, từ trái sang phải. Khung đầu, bàn tay là một mái chèo phẳng không có khe, và một dải tế bào giữa các tia ngón tay được tô một màu sẫm. Khung hai, các tế bào tô màu đã biến mất và những khe nông mở ra giữa các ngón. Khung ba, các ngón đứng tự do, mỗi ngón tách khỏi ngón bên cạnh."}
Bàn tay của bạn khởi đầu là một mái chèo phẳng. Các tế bào trong dải sẫm không dạt sang bên. Chúng chết đi, có chủ đích và đúng lúc, và đó là lí do bạn có năm ngón tay tự do chứ không phải một bàn tay có màng.
:::

Một con vịt có bàn chân có màng, còn bạn có một bàn tay ngón rời. Khác biệt không nằm ở chỗ bàn tay bạn mọc các ngón ra từ một mỏm cụt. Sớm trong bụng mẹ, bàn tay bạn và bàn chân vịt trông khá giống nhau: một tấm phẳng với các ngón được vẽ sẵn bên trong nhưng nối với nhau bằng mô. Rồi, ở bàn tay bạn, các tế bào của mô đó chết đi. Ở bàn chân vịt chúng được lệnh sống, và màng ở lại. Vậy một bàn tay được cắt ra từ một tấm phẳng, như người thợ điêu khắc cắt một hình từ đá, và cái chết là con dao.

Điều này lúc đầu nghe lạ. Ta nghĩ về cái chết trong một cơ thể như một tổn hại: một vết bỏng, một vết cắt, một sự thiếu máu. Nhưng một cơ thể khoẻ mạnh giết hàng tỉ tế bào của chính nó mỗi ngày, theo trật tự, và sẽ sinh bệnh nếu thiếu điều đó. Trong chương này bạn gặp cái chết có trật tự ấy, gọi là [[apoptosis>]], và bạn thấy vì sao một cơ thể cần nó. Rồi bạn gặp lỗi ngược lại: những tế bào không chịu chết và không chịu dừng phân chia, vốn là gốc của ung thư. Hai điều ấy là một câu chuyện kể từ cả hai đầu. Một tế bào sống giữa một tín hiệu để phân chia và một tín hiệu để chết, và sức khoẻ là sự cân bằng của hai điều đó.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao một cơ thể khoẻ mạnh giết tế bào của chính nó có chủ đích, và nêu một ví dụ mà bạn thấy được ngay trên bàn tay mình;
- phân biệt apoptosis với cái chết do tổn thương, và nói mỗi loại làm gì với các tế bào xung quanh;
- dùng một con số để nói cơ thể bạn thay bao nhiêu tế bào mỗi ngày, và nói phần lớn chúng đến từ đâu;
- mô tả cái chết của một tế bào như một chương trình mà các protein khác giữ cho đóng lại, và nêu tên thí nghiệm trên một con giun đã tìm ra nó;
- giải thích ung thư là sự mất kiểm soát đối với sự phân chia và đối với các điểm kiểm tra của @sec:cells-that-do-not-stop, chứ không phải là một lỗi đơn lẻ;
- nói các nguyên nhân đã biết của ung thư là gì, và chúng giải thích được bao nhiêu phần số ca;
- kể câu chuyện về các tế bào HeLa, và nói nó dạy ta điều gì về những tế bào không dừng lại và về sự đồng thuận.

## Bạn đã sẵn sàng chưa?

Hãy trả lời bốn câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:c1-15-ready
1. Điều gì xảy ra trong một vòng của chu kì tế bào, và các điểm kiểm tra có thể dừng nó là gì? (Chương 13 của tập này.)
2. Điều gì giữ các tế bào của một mô với nhau, và chất nền quanh chúng là gì? (Chương 11 của tập này.)
3. Một gene được đọc thành một protein. Nêu hai bước, và nói bước nào tạo ra protein. (Chương 7 của tập này, và Tập S17.)
4. Số tế bào giữ nguyên khi số sinh bằng số chết. Hãy viết điều kiện đó thành một phương trình với một tốc độ sinh và một tốc độ chết. (Toán học phổ thông.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:c1-15-chapter-map. Nửa đầu nói về những tế bào chết khi chúng nên chết. Nửa sau nói về những tế bào không chết.

::: figure fig:c1-15-chapter-map {fig=c1-15-chapter-map width=0.9 alt="Một con đường có bốn chặng. Cái chết có chủ đích dẫn tới cơ thể giữ nguyên số đếm, rồi dẫn tới tế bào tự tháo rời mình ra sao. Một mũi tên sau đó băng qua tới những tế bào không dừng lại. Một hộp cho xuyên các thang bậc treo dưới con đường. Mỗi chặng có một hình nhỏ."}
Chương rẽ hướng ở giữa. Ba chặng đầu nói về cái chết có trật tự, và chặng cuối nói về sự thất bại của nó: những tế bào bỏ qua tín hiệu dừng lại.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai cũng có ích: bạn sẽ biết lúc mình đổi ý.

1. Bàn tay bạn khởi đầu là một mái chèo phẳng không có khe giữa các ngón. Điều gì đã dọn bỏ mô giữa chúng: các ngón đẩy nó sang bên khi chúng lớn lên, hay các tế bào ở đó chết ngay tại chỗ? Hãy vẽ điều bạn nghĩ mái chèo trông ra sao ngay trước khi các khe mở ra.
2. Một người lớn khoẻ mạnh có khoảng 30 nghìn tỉ tế bào, và số đó giữ gần như ổn định trong nhiều năm [@sender2021]. Cơ thể tạo khoảng 330 tỉ tế bào mới mỗi ngày. Khoảng bao nhiêu tế bào phải chết mỗi ngày để giữ số đếm ổn định: nhiều hơn hẳn, ít hơn hẳn, hay xấp xỉ bằng?

@sec:death-on-purpose trả lời câu hỏi thứ nhất, và @sec:the-body-keeps-the-count trả lời câu hỏi thứ hai.
