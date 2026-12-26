---
title: Ghi chú
source: content/F4-experiments-and-statistics/10-the-p-value/notes.md
source_hash: 9691d502
translator: agent:f4-ch10
reviewed_by: ""
---

## Nói về nó

1. Chương nói 0,05 là một quy ước, không phải một định luật. Nếu ngày mai một lĩnh vực đồng ý dời vạch của nó sang 0,005, điều gì sẽ tốt lên và điều gì sẽ tệ đi? Hãy nghĩ về cả hai kiểu sai lầm, và về các hiệu ứng nhỏ, thật mà một vạch chặt hơn sẽ bắt đầu bỏ sót.
2. Một kết quả không có ý nghĩa thường được tường thuật như cho thấy không có hiệu ứng. Vì sao điều đó sai, và một người viết cẩn thận sẽ nói gì thay vào đó khi một nghiên cứu nhỏ trở về trên vạch? Hãy nghĩ về khác biệt giữa một ô trống thật và một nghiên cứu quá nhỏ để phân định.
3. Tỉ lệ nền sau một phép thử là một phán đoán, không phải một phép đo: ý tưởng có khả năng là thật đến đâu trước khi bạn nhìn? Có công bằng không khi để phán đoán ấy thay đổi mức bạn tin một giá trị p, khi hai người có thể phán đoán tỉ lệ nền khác nhau? Điều gì giữ cho việc này không thành một cách gạt bỏ bất kì kết quả nào bạn không thích?

Một thứ để thử với một người bạn: mỗi người viết ra mười câu hỏi có-hoặc-không về thế giới, vài câu có đáp án cả hai bạn đều biết là đúng và vài câu cả hai đều biết là sai, rồi bạn kiểm chúng bằng một quy tắc tung xu dựng lên gọi một câu là đúng ở p dưới 0,05. Hãy đếm bao nhiêu câu sai lọt qua. Bạn sẽ thấy tỉ lệ báo động giả bằng xương bằng thịt, và thấy vì sao phần các lời gọi đúng của bạn tùy vào bạn khởi đầu với bao nhiêu câu đúng.

## Lịch sử

Giá trị p và mức ý nghĩa đến từ hai trường phái không đồng ý nhau. Ronald Fisher đặt ra giá trị p cho các nhà khoa học làm việc trong *Statistical Methods for Research Workers* năm 1925, và ông đưa ra một trên hai mươi như một vạch tiện tay trong khi nói rõ ràng rằng người làm việc nên chọn một mức cho hợp với trường hợp [@fisher1925]. Ông mở rộng lời trình bày trong *The Design of Experiments* năm 1935, nơi logic của giả thuyết không và phép thử ý nghĩa lấy hình dạng lâu bền của chúng [@fisher1935]. Với Fisher, giá trị p là một thước đo việc dữ liệu khớp với giả thuyết không thế nào, đọc mới lại mỗi lần, không phải một quy tắc cố định.

Ngôn ngữ của hai sai lầm, mức ý nghĩa như một tỉ lệ bạn cố định từ trước, và lực của một phép thử đến từ Jerzy Neyman và Egon Pearson đầu thập niên 1930, những người dựng việc kiểm định như một quy tắc quyết định giữa hai giả thuyết với các tỉ lệ sai lầm dài hạn đã biết. Sai lầm loại I và loại II, và cuộc đánh đổi giữa chúng, thuộc về khuôn khổ của họ. Phép thử trong sách giáo khoa dạy ngày nay là một pha trộn của hai trường phái, giá trị p của Fisher rót vào cái vạch cố định của Neyman và Pearson, và pha trộn ấy giấu một bất đồng thật về việc một phép thử để làm gì.

Các cách đọc sai cũ ngang với phương pháp, và các lời cảnh báo chống chúng đã to dần. Jacob Cohen đặt ra xác suất có điều kiện bị tráo bằng lời rõ ràng năm 1994, dưới tiêu đề rằng trái đất tròn ở p dưới 0,05 [@cohen1994]. John Ioannidis lập luận năm 2005 rằng hầu hết các phát hiện công bố là sai, đem tỉ lệ nền ra ánh sáng [@ioannidis2005]. David Colquhoun tính phép toán phát hiện sai cho các nhà sinh học năm 2014 và thúc đẩy lí lẽ cho việc lặp lại [@colquhoun2014]. Năm 2016 Hội Thống kê Hoa Kỳ đã làm bước hiếm hoi là ra một tuyên bố chính thức về giá trị p, liệt kê nó không là gì và cảnh báo chống bức tường 0,05 [@wasserstein2016].

## Nơi ý tưởng được dùng

Giá trị p nằm ở cuối gần như mọi phép thử trong tập này. Phép so sánh hai nhóm của Chương 11 báo cáo một cái, và các phép thử cho số đếm và cho hơn hai nhóm trong các chương sau cũng vậy. Mức ý nghĩa và hai sai lầm trở lại ở Chương 15, nơi câu hỏi cần đo bao nhiêu đơn vị thật ra là câu hỏi bạn muốn bao nhiêu lực chống lại một hiệu ứng bị bỏ sót. Tỉ lệ nền và bài toán phát hiện sai quay lại ở bất cứ đâu nhiều phép thử được chạy cùng lúc, như trong việc nghiên cứu nhiều gen, nơi cần một quy tắc chặt hơn một vạch 0,05 duy nhất. Thói quen chương này dạy, đọc cỡ hiệu ứng và khoảng của nó bên cạnh giá trị p, đi vào mọi kết quả bạn sẽ báo cáo.

## Sách khác

- *The Analysis of Biological Data* dựng giá trị p từ việc ngẫu nhiên hóa trên dữ liệu sinh học thật và giữ ý nghĩa bằng lời thường suốt dọc [@whitlock2020].
- *The Design of Experiments* là nơi phép thử ý nghĩa lấy hình dạng lâu bền của nó, vẫn đáng đọc cho chính giọng của Fisher [@fisher1935].

## Các bài báo chính

- Fisher trao cho các nhà khoa học làm việc giá trị p và vạch một-trên-hai-mươi, với lời cảnh báo hợp mức với trường hợp [@fisher1925].
- Cohen đặt ra xác suất có điều kiện bị tráo, phép tráo ở gốc của hai cách đọc sai thường gặp nhất [@cohen1994].
- Ioannidis đem tỉ lệ nền ra ánh sáng và lập luận rằng hầu hết các phát hiện công bố là sai [@ioannidis2005].
- Colquhoun tính phép toán phát hiện sai cho các nhà sinh học và thúc đẩy lí lẽ cho việc lặp lại [@colquhoun2014].
- Hội Thống kê Hoa Kỳ đặt ra, trong một tuyên bố chính thức, giá trị p là gì và không là gì [@wasserstein2016].
