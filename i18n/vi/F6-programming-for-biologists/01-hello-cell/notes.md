---
title: Ghi chú
source: content/F6-programming-for-biologists/01-hello-cell/notes.md
source_hash: "5432b06c"
translator: agent:f6-ch01
reviewed_by: ""
---

## Bàn về nó

1. Một uỷ ban đã đổi tên các gene người vì điều mà bảng tính làm với chúng. Để những cái tên phải nhường có đúng không, hay công cụ mới là thứ phải đổi? Hãy nghĩ tới người đọc các bài báo cũ, và tới nhiều người sẽ không bao giờ đổi một thiết đặt.
2. Cỗ máy trong hoạt động của @sec:a-recipe-for-a-machine không hỏi gì và không đoán gì. Khi nào một người giúp việc như thế tốt hơn một người tử tế hay lấp chỗ trống? Hãy nghĩ tới một căn bếp, một bệnh viện và một trường học.
3. Một bài báo đã đăng có một bảng trong đó ba tên gene là ngày tháng. Bạn là người đầu tiên nhận ra. Bạn viết cho ai, và nói gì trong hai câu đầu?

Một việc để thử: hãy đọc thông báo của một ứng dụng hoặc một thiết bị trong nhà khi nó nói rằng nó không làm được điều gì đó. Thông báo ấy có địa chỉ và lí do như lá thư của trình biên dịch không? Hãy viết một thông báo tốt hơn.

## Lịch sử

Một cỗ máy biến văn bản thành chương trình từng là một ý tưởng lạ. Những người lập trình cho các máy tính đầu tiên viết ra con số, hoặc viết mã thay cho con số. Trong các năm 1951 và 1952, Grace Hopper viết một hệ thống cho một máy tính thời ấy. Hệ thống này ghép một chương trình từ những phần đã viết sẵn, và bà kể về nó trong một bài báo có tên "The education of a computer" (việc dạy dỗ một chiếc máy tính) [@hopper1952]. Người ta hay gọi nó là trình biên dịch đầu tiên, dù nó làm được ít hơn một trình biên dịch ngày nay, vốn đọc trọn một ngôn ngữ làm ra cho con người.

Thói quen viết chương trình đầu tiên để in một lời chào được biết đến rộng rãi nhờ một cuốn sách năm 1978 về ngôn ngữ C, của Brian Kernighan và Dennis Ritchie [@kernighan1978]. Chương trình của họ in dòng "hello, world". Chương trình của ta chào một tế bào.

Go trẻ hơn. Robert Griesemer, Rob Pike và Ken Thompson bắt đầu phác nó lên bảng trắng vào tháng 9 năm 2007, và nó được công bố vào tháng 11 năm 2009 dưới dạng một dự án mã nguồn mở: ai cũng được đọc mã nguồn của nó và sửa đổi nó [@gofaq2026]. Chương trình biên dịch văn bản Go của bạn cũng là một văn bản mà bạn đọc được.

Các tên gene cũng có lịch sử. Barry Zeeberg và các cộng sự mô tả rắc rối này năm 2004, sau khi vài cái tên trong dữ liệu của chính họ đã biến thành ngày tháng, và cảnh báo rằng không thể hoàn tác thay đổi ấy [@zeeberg2004]. Các cuộc khảo sát năm 2016 và 2021 cho thấy nó đã lan xa đến đâu [@ziemann2016; @abeysooriya2021]. Quy tắc mới năm 2020 cho tên gene người đã bỏ các ngày tháng ra khỏi kí hiệu [@bruford2020].

## Ý này được dùng ở đâu

Một văn bản mà máy thực hiện đứng sau mỗi dụng cụ bạn sẽ gặp trong bộ sách này: chiếc cân hiện khối lượng, chiếc máy ảnh trên kính hiển vi, cỗ máy đọc DNA. Trong tập này, các chương tiếp theo mỗi lần thêm một thứ vào chương trình của bạn. Chương 2, Tên và số, cho nó những giá trị có đơn vị. Chương 6, Kiểm thử, cho nó một cách tự kiểm tra. Chương 8, Trình tự, cho nó đọc hệ gene của một virus. Chương 16, Để lại dấu vết, bảo đảm rằng một người lạ chạy được nó.

## Sách khác

- *The Go Programming Language* của Alan Donovan và Brian Kernighan là cuốn sách dành cho người đọc muốn biết trọn ngôn ngữ. Nó đi nhanh hơn tập này và cần bạn đã luyện tập đôi chút [@donovan2015].
- Trang "Tutorial: Get started with Go" của những người làm ra ngôn ngữ dẫn bạn qua chương trình đầu tiên rồi tới một chương trình dùng công trình của người khác. Trang này miễn phí [@gotutorial2026].

## Các bài báo chính

- M. Abeysooriya và các cộng sự, "Gene name errors: Lessons not learned" (2021), là một bài ngắn, đọc miễn phí, và kết thúc bằng những lời khuyên bạn làm theo được ngay hôm nay [@abeysooriya2021].
- B. R. Zeeberg và các cộng sự, "Mistaken identifiers" (2004), là mô tả đầu tiên, kể như một truyện trinh thám [@zeeberg2004].
- G. Wilson và các cộng sự, "Good enough practices in scientific computing" (2017), liệt kê những thói quen nhỏ cho người viết chương trình bên cạnh việc nghiên cứu. Hãy đọc nó bây giờ, rồi đọc lại sau Chương 16 [@wilson2017].
