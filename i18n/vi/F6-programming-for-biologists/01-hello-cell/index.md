---
title: Xin chào, tế bào
source: content/F6-programming-for-biologists/01-hello-cell/index.md
source_hash: "75433714"
translator: agent:f6-ch01
reviewed_by: ""
---

::: figure fig:f6-01-opening-plate {fig=f6-01-opening-plate width=1 alt="Hai hình vẽ của cùng một bảng nhỏ đặt cạnh nhau, phía trên là một tế bào nấm men đang nảy chồi. Tế bào nấm men gồm một tế bào mẹ lớn, tròn, có nhân, và một chồi nhỏ hơn ở trên. Một vòng sẫm màu đánh dấu chỗ thắt hẹp giữa hai phần. Bảng bên trái có tiêu đề trước và chứa bốn tên gene SEPT1, TP53, MARCH1 và ACTB. Một mũi tên ghi mở ra rồi lưu lại dẫn sang bảng bên phải có tiêu đề sau. Bảng này chứa 1-Sep, TP53, 1-Mar và ACTB. Hai ô 1-Sep và 1-Mar có nền màu."}
Một bảng, trước và sau khi một bảng tính mở nó ra. Septin là những protein dựng nên một chiếc vòng, ở đây là tại chỗ thắt giữa tế bào nấm men và chồi của nó. Tên của một gene septin ở người, SEPT1, đã thành ngày 1 tháng 9, còn MARCH1 thành ngày 1 tháng 3. Hai tên kia thoát nạn.
:::

Hãy nhìn chỗ thắt của tế bào nấm men trong @fig:f6-01-opening-plate. Trước khi chồi mọc ra, tế bào đặt sẵn một vòng protein ở đúng chỗ đó [@merlini2012]. Các protein ấy là septin, và người cũng có chúng [@mostowy2012]. Vì thế, một nhà sinh học nghiên cứu cách tế bào phân chia sẽ có trong tay một bảng với những tên như SEPT1, kí hiệu cũ của một [[gene>]] septin ở người.

Một hôm, người ấy mở bảng bằng một chương trình bảng tính để sắp xếp, lưu lại rồi gửi cho tạp chí. Ô từng chứa SEPT1 bây giờ chứa 1-Sep. Bảng tính đã tưởng một cái tên là một ngày. Không có thông báo nào hiện ra, và bảng trông vẫn gọn gàng như trước.

Chuyện này có hay xảy ra không? Năm 2021, Mandhri Abeysooriya và các cộng sự lục tìm trong các bài báo về hệ gene của những năm 2014 đến 2020. Họ tìm được 11 117 bài báo có kèm một danh sách tên gene trong tệp bảng tính. Trong 3 436 bài, tức 30,9 %, có ít nhất một tên gene đã biến thành ngày tháng hoặc thành số [@abeysooriya2021].

Những người làm ra các bảng ấy không cẩu thả hơn bạn hay tôi. Bài báo nào cũng có tác giả, người phản biện và người đọc. Cái khó là sự thay đổi diễn ra trong im lặng. Chương này mở đầu cả tập bằng một loại công cụ khác: một văn bản ngắn nói rõ từng bước một, để bạn đọc được nó, chạy lại nó và tìm ra bước đã đi sai. Văn bản ấy là một chương trình, và hôm nay bạn sẽ viết chương trình đầu tiên của mình. Máy làm gì với những từ mà bạn đưa cho nó?

## Mục tiêu

Sau chương này bạn có thể:

- nói chương trình là gì, và dự đoán máy sẽ làm gì với một loạt chỉ dẫn khi nó hiểu từng từ đúng như đã viết;
- viết một chương trình có một chỉ dẫn bằng ngôn ngữ Go, chạy nó, và dùng nó vẽ một tế bào;
- đổi một từ trong chương trình, dự đoán kết quả mới, rồi so với những gì màn hình cho thấy;
- đọc từng phần của một thông báo lỗi: tệp, dòng, cột, và điều mà máy không chấp nhận được;
- nói trình biên dịch làm gì, và vì sao một chương trình chạy được vẫn có thể nói sai.

## Bạn đã sẵn sàng chưa?

Chương này không cần bạn biết lập trình, cũng không cần toán. Bốn câu hỏi dưới đây hỏi một chút sinh học và một thói quen từ Tập F4. Câu trả lời nằm ở đầu phần lời giải.

::: check chk:f6-01-ready
1. Tế bào nấm men tạo ra một tế bào mới bằng cách nào?
2. Tế bào phải làm gì với DNA của nó trước khi phân chia, và vì sao?
3. Một phân tích có [[reproducibility|tính tái lập]] nghĩa là gì? (Tập F4, Chương 16.)
4. Vì sao bạn giữ nguyên dữ liệu gốc của một thí nghiệm và chỉ làm việc trên bản sao?
:::

## Bản đồ của chương

@fig:f6-01-chapter-map chỉ đường đi. Bạn bắt đầu với giấy, chuyển sang màn hình, và kết thúc ở điều mà màn hình không thể cho bạn biết.

::: figure fig:f6-01-chapter-map {fig=f6-01-chapter-map width=1 alt="Một con đường uốn lượn với năm trạm đánh số, mỗi trạm có một hình nhỏ. Một, một công thức, là một tờ giấy vẽ một tế bào. Hai, chương trình đầu tiên, là một màn hình hiện một tế bào nấm men ghép từ các kí hiệu. Ba, đổi một từ, là một tế bào nấm men và một cây bút chì. Bốn, một thông báo lỗi, là một phong bì đã mở. Năm, từ mã nguồn đến máy, là một tờ văn bản với mũi tên dẫn tới một khối sẫm màu."}
Năm trạm. Bạn viết một công thức cho một người đóng vai cỗ máy trong @sec:a-recipe-for-a-machine, chạy một chương trình trong @sec:first-program-prints-a-cell, và sửa nó trong @sec:one-word-changed. Rồi bạn đọc một thông báo lỗi trong @sec:an-error-message-is-a-letter, và xem chuyện gì diễn ra giữa văn bản của bạn và máy trong @sec:from-source-to-machine.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại. Đoán sai cũng có ích như đoán đúng, vì bạn sẽ nhận ra đúng lúc mình đổi ý.

1. Bạn quên một dấu ngoặc kép trong một chương trình bảy dòng. Máy sẽ làm gì: đoán ý bạn, chạy các dòng còn lại, hay không chạy gì cả?
2. Một chương trình in ra bốn câu kể tế bào phân chia thế nào, và một câu nằm sai chỗ nên phần sinh học bị sai. Máy có phàn nàn không?

@sec:an-error-message-is-a-letter trả lời câu thứ nhất, còn @sec:one-word-changed trả lời câu thứ hai.
