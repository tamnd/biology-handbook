---
title: Bài tập
source: content/F4-experiments-and-statistics/16-the-honest-report/exercises.md
source_hash: 2b319538
translator: agent:f4-ch16
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy hỏi: lựa chọn được đưa ra trước hay sau dữ liệu, và một nhóm khác có soát được nó không?

::: exercise exr:f4-16-three-things {level=1 kind=context}
Một người bạn sắp bắt đầu một thí nghiệm. Gọi tên ba thứ mà một kế hoạch viết ra nên cố định trước khi thu bất kì dữ liệu nào, và nói trong một câu việc cố định mỗi thứ bảo vệ điều gì.
:::

::: exercise exr:f4-16-count-sixty {level=1 kind=computation}
Một nhóm chạy 60 phép thử trên một tập dữ liệu, mỗi phép ở vạch 1 trên 20. Không cách xử lí nào có hiệu ứng thật.

1. Bạn chờ đợi chừng bao nhiêu trong 60 phép thử cho kết quả có ý nghĩa do ngẫu nhiên?
2. Nói vì sao chỉ báo cáo những phép có ý nghĩa thì cho một bức tranh sai.
:::

::: exercise exr:f4-16-which-are-phacking {level=1 kind=context}
Với mỗi cách làm dưới đây, nói nó có phải p-hacking không và vì sao.

1. Thử ba cách chấm kết quả rồi báo cáo cách có giá trị p nhỏ nhất.
2. Thu dữ liệu cho tới khi giá trị p tụt xuống dưới vạch, rồi dừng.
3. Chạy đúng một phép thử có tên trong kế hoạch và báo cáo giá trị p của nó, lớn hay nhỏ.
:::

::: exercise exr:f4-16-missing-numbers {level=1 kind=context}
Một báo cáo chỉ nói rằng một cách xử lí có hiệu ứng có ý nghĩa thống kê. Gọi tên hai điều người đọc vẫn chưa biết được từ đó, và nói con số nào sẽ cung cấp mỗi điều.
:::

::: exercise exr:f4-16-harking-define {level=1 kind=context}
Bằng lời của bạn, nói HARKing là gì, và cho một dấu hiệu trong một bài báo có thể gợi ý rằng một giả thuyết được chọn sau kết quả chứ không phải trước.
:::

::: exercise exr:f4-16-forking-paths {level=2 kind=computation}
Một phân tích có ba chỗ rẽ, mỗi chỗ có hai nhánh: trung bình hay trung vị, giữ hay bỏ một giá trị ngoại lai, và mọi con vật hay chia theo giới.

1. Có bao nhiêu lối trọn vẹn đi qua ba chỗ rẽ?
2. Nếu cách xử lí không làm gì cả, cơ hội một lối bất kì cho kết quả có ý nghĩa là 1 trên 20. Cơ hội ít nhất một trong các lối cho kết quả có ý nghĩa là chừng bao nhiêu, nếu bạn có thể đi hết chúng?
3. Nói điều này cho thấy gì về việc chỉ báo cáo lối đã đạt.
:::

::: exercise exr:f4-16-two-intervals {level=2 kind=data}
Hai cách xử lí đều cho kết quả có ý nghĩa so với đường không hiệu ứng. Cách thứ nhất có hiệu ứng 3 đơn vị với một khoảng 95 phần trăm từ 2,5 đến 3,5. Cách thứ hai có hiệu ứng 3 đơn vị với một khoảng 95 phần trăm từ 0,1 đến 5,9.

1. Nói mỗi khoảng cho bạn biết gì về mức chắc chắn của bạn đối với cỡ của hiệu ứng.
2. Nói bạn sẽ tin kết quả nào hơn để hành động theo, và vì sao.
3. Cả hai báo cáo dùng cùng một chữ, có ý nghĩa. Giải thích vì sao chữ đó giấu đi khác biệt này.
:::

::: exercise exr:f4-16-same-p {level=2 kind=data}
Hai nghiên cứu thử cùng một loại thuốc và mỗi nghiên cứu báo cáo một giá trị p là 0,03. Nghiên cứu thứ nhất đo 1.000 bệnh nhân và thấy huyết áp giảm 1 milimét thủy ngân, với một khoảng từ 0,1 đến 1,9. Nghiên cứu thứ hai đo 40 bệnh nhân và thấy mức giảm 12 milimét thủy ngân, với một khoảng từ 1 đến 23.

1. Nói bằng lời mỗi nghiên cứu đã tìm thấy gì, dùng hiệu ứng và khoảng của nó.
2. Giải thích vì sao hai giá trị p khớp nhau không có nghĩa là hai nghiên cứu nói cùng một điều.
3. Nói nghiên cứu nào, nếu có, cho một lí do để thay đổi cách điều trị bệnh nhân, và vì sao.
:::

::: exercise exr:f4-16-write-a-plan {level=2 kind=context}
Một người làm vườn muốn thử xem phân bón từ rong biển có làm cây cà chua cho nhiều quả hơn nước thường không.

1. Viết một kế hoạch ngắn cố định câu hỏi, so sánh duy nhất, kết cục được đo, số cây trong mỗi nhóm, và vạch ý nghĩa.
2. Nói những phần nào trong kế hoạch của bạn phòng p-hacking, và phòng thế nào.
3. Gọi tên một điều người làm vườn có thể nhận thấy trong lúc nhìn vào dữ liệu mà thuộc về một nghiên cứu sau, không thuộc về kết quả của nghiên cứu này.
:::

::: exercise exr:f4-16-peeking {level=2 kind=context}
Một nhóm thu dữ liệu từng con vật một và chạy phép thử sau mỗi con mới, dừng lại lần đầu tiên giá trị p rơi xuống dưới vạch.

1. Nói vì sao thói quen này làm một báo động giả dễ xảy ra hơn một phép thử duy nhất ở một cỡ mẫu cố định.
2. Giải thích kế hoạch nên cố định điều gì thay vào đó để chặn nó.
3. Gọi tên chương của tập này nói cách chọn cỡ mẫu từ trước.
:::

::: exercise exr:f4-16-judge-headline {level=2 kind=context}
Một tít báo viết: "Nghiên cứu cho thấy người uống cà phê sống lâu hơn." Nghiên cứu đã đo bốn mươi loại đồ ăn thức uống và thử từng loại với tuổi thọ, và cà phê là loại cho kết quả có ý nghĩa.

1. Nói vì sao kết quả có ý nghĩa cho cà phê tự nó là bằng chứng yếu.
2. Nói báo cáo sẽ cần cho thấy điều gì để kết quả về cà phê mang đúng tỉ lệ báo động giả đã nêu.
3. Giải thích người đọc có thể phân biệt câu chuyện này với một nghiên cứu vốn chỉ định thử cà phê bằng cách nào.
:::

::: exercise exr:f4-16-registered-report-design {level=3 kind=context}
Một phòng thí nghiệm lên kế hoạch một báo cáo đăng kí, trong đó tạp chí xét kế hoạch trước khi thu bất kì dữ liệu nào và đồng ý công bố kết quả dù nó ra sao.

1. Mô tả phòng thí nghiệm nộp gì trước khi thu dữ liệu, và nộp gì sau đó.
2. Giải thích điều này gỡ bỏ khu vườn những lối rẽ nhánh và việc kể câu chuyện như một dự đoán thế nào.
3. Giải thích nó còn ngăn một kết quả không có hiệu ứng khỏi bị bỏ lại không công bố thế nào, và vì sao điều đó quan trọng cho hồ sơ của cả một ngành.
:::

::: exercise exr:f4-16-replication {level=3 kind=context}
Một dự án lớn lặp lại 100 nghiên cứu đã công bố với các mẫu được định đủ lớn để tìm ra các hiệu ứng lần đầu. Chưa tới một nửa cho kết quả có ý nghĩa ở lần thứ hai, và hiệu ứng trung bình chỉ chừng một nửa cỡ được báo cáo lần đầu.

1. Đưa ra hai lí do, từ chương này, vì sao vòng thứ hai tìm thấy các hiệu ứng nhỏ hơn và ít hơn vòng thứ nhất.
2. Giải thích vì sao điều này, tự nó, không có nghĩa là các nghiên cứu lần đầu thiếu trung thực.
3. Nói điều gì phải đúng về các nghiên cứu lần đầu thì dự án mới lặp lại được chúng.
:::

::: exercise exr:f4-16-harking-paper {level=3 kind=context}
Tìm một bài báo khoa học, một tin tức hay một khẳng định trong sách giáo khoa báo cáo một kết quả có ý nghĩa duy nhất từ một nghiên cứu đã đo nhiều thứ.

1. Nói cái gì đã được đo, bao nhiêu kết cục đã được thử, và kết cục nào được báo cáo.
2. Đánh giá xem báo cáo có cho thấy dấu hiệu của p-hacking hay HARKing không, nêu các dấu hiệu bạn đã dùng.
3. Mô tả kế hoạch mà các tác giả đã có thể đăng kí trước, và nói khi đó người đọc có thể soát được điều gì.
:::

::: exercise exr:f4-16-preregister-your-own {level=3 kind=data}
Lấy một câu hỏi nhỏ mà bạn tự đo được, chẳng hạn một máy bay giấy có đầu cánh gập có bay xa hơn một chiếc không gập hay không.

1. Trước khi phóng bất cứ thứ gì, viết một kế hoạch cố định so sánh, kết cục, số lần phóng cho mỗi kiểu, và vạch ý nghĩa.
2. Thu dữ liệu, chỉ chạy so sánh đã định trước, và báo cáo hiệu ứng với một khoảng thô.
3. Viết hai hoặc ba câu về bất cứ điều gì bạn nhận thấy trong lúc nhìn vào dữ liệu, dán nhãn nó là tìm thấy về sau, và nói một nghiên cứu mới sẽ cần làm gì để thử nó.
:::
