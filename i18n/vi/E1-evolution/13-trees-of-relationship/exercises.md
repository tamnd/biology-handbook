---
title: Bài tập
source: content/E1-evolution/13-trees-of-relationship/exercises.md
source_hash: ccc02804
translator: agent:e1-ch13
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy vẽ mỗi cây ra giấy. Một ngón tay trên giấy tìm ra những lỗi mà mắt không thấy.

::: exercise exr:e1-13-read-a-plant-tree {level=1 kind=context}
Trong một cây, lúa mì và lúa gạo gặp nhau trước. Tiếp theo cặp này gặp cây đậu, rồi cây thông nhập vào, và cuối cùng là dương xỉ.

1. Hãy vẽ cây với thời gian đi từ dưới lên trên.
2. Lúa gạo gần với đậu hơn hay với thông hơn? Hãy nêu nút quyết định điều đó.
3. Dương xỉ gần với lúa mì hơn hay với thông hơn?
4. Hãy cho biết nhóm chị em của đậu.
:::

::: exercise exr:e1-13-same-tree {level=1 kind=context}
Dấu ngoặc có thể thay cho một cây: ((A, B), C) nói rằng A và B gặp nhau trước rồi C nhập vào. Những cách viết nào trong bốn cách sau chỉ cùng một cây?

1. (((A, B), C), D)
2. (D, (C, (B, A)))
3. ((A, B), (C, D))
4. ((C, (A, B)), D)
:::

::: exercise exr:e1-13-rows {level=1 kind=computation}
Một cây có bảy loài đang sống, và nút nào cũng có hai nhánh.

1. Cây có bao nhiêu nút?
2. Các ngọn có thể đứng theo bao nhiêu cách xếp hàng khác nhau?
3. Một người bạn vẽ mỗi cách trong một giây. Bạn ấy cần bao lâu để vẽ hết?
:::

::: exercise exr:e1-13-clade-or-not {level=1 kind=context}
Hãy dùng cây trong hình (b) của @fig:e1-13-ladder-and-tree. Theo nghĩa cũ, "vượn" là khỉ đột, tinh tinh và những loài giống chúng, không kể người.

1. Nhóm này có phải là một nhánh tiến hoá không? Nó cần bao nhiêu nhát cắt?
2. Bạn phải thêm loài nào để nó thành một nhánh tiến hoá?
3. "Mọi con vật trong hình không phải là người" có phải là một nhánh tiến hoá không?
:::

::: exercise exr:e1-13-count-a-matrix {level=2 kind=data}
Bốn loài cây A, B, C, D và một nhóm ngoài O có các đặc điểm sau. Dữ liệu là bịa ra.

| Đặc điểm | O | A | B | C | D |
| --- | --- | --- | --- | --- | --- |
| 1 | không | có | có | có | có |
| 2 | không | có | có | không | không |
| 3 | không | có | có | có | không |
| 4 | không | không | có | có | không |
| 5 | không | không | không | không | có |
| 6 | không | có | có | không | không |

1. Những đặc điểm nào chọn được giữa các cây, và những đặc điểm nào thì không?
2. Hãy đếm số thay đổi trên cây (((A, B), C), D) và trên cây (((B, C), A), D).
3. Bạn chọn cây nào? Khi đó đặc điểm nào có lẽ đã xuất hiện từ hai nguồn riêng hoặc đã bị mất?
:::

::: exercise exr:e1-13-count-letters {level=2 kind=data}
Mười hai chữ của một gene ở một nhóm ngoài và ba loài bọ cánh cứng. Các chữ là bịa ra.

- nhóm ngoài: ACGTTACGGATC
- bọ 1: ACATTACGGCTC
- bọ 2: ACATTGCGGCTC
- bọ 3: ACGTTGCGTATC

1. Những vị trí nào có khác biệt?
2. Hãy chia các vị trí này thành phiếu bầu và thay đổi của một con riêng rẽ.
3. Cặp nào có nhiều phiếu nhất? Cây tốt nhất cần tất cả bao nhiêu thay đổi?
:::

::: exercise exr:e1-13-support-of-few {level=2 kind=computation}
Một gene bịa ra có 500 cột. Ba cột trong số đó bỏ phiếu cho cặp A và B. Không cột nào bỏ phiếu cho cặp khác.

1. Một mẫu mới được rút từ các cột, rút xong trả lại. Xác suất để một lần rút trượt cả ba cột có phiếu là bao nhiêu?
2. Xác suất để cả 500 lần rút đều trượt chúng là bao nhiêu?
3. Trong 1000 mẫu lặp lại, bạn mong đợi A và B thắng ở bao nhiêu mẫu? Hãy so sánh với ví dụ một cột trong bài.
:::

::: exercise exr:e1-13-votes-to-changes {level=2 kind=derivation}
Trong một phép thử với ba con vật và một nhóm ngoài, $a$ vị trí bỏ phiếu cho cặp thứ nhất, $b$ cho cặp thứ hai và $c$ cho cặp thứ ba. Mỗi phiếu hợp với cây tốn một thay đổi, và mỗi phiếu khác tốn hai.

1. Hãy viết số thay đổi cho từng cây trong ba cây.
2. Hãy chứng tỏ rằng cây có nhiều phiếu nhất luôn có ít thay đổi nhất.
3. Hai cây hoà nhau. Điều này nói gì về $a$, $b$ và $c$?
:::

::: exercise exr:e1-13-gorilla-share {level=2 kind=estimation}
Ở khoảng 30 phần trăm hệ gene, khỉ đột được xếp với người hoặc với tinh tinh, chứ không phải người với tinh tinh. Khi các bản sao đi qua quần thể chung mà không gặp nhau, ba cặp có khả năng gặp nhau trước như nhau.

1. Phần nào của hệ gene xếp khỉ đột với người?
2. Ở phần nào của hệ gene, các bản sao của người và tinh tinh đã đi qua quần thể chung mà không gặp nhau?
3. Ở phần nào chúng đã gặp nhau bên trong quần thể ấy?
:::

::: exercise exr:e1-13-outbreak {level=2 kind=data}
Năm người trong một thành phố có cùng một loại virus. A và B đã nằm ở bệnh viện 1, C và D ở bệnh viện 2, còn E không nằm ở đâu cả. Bảng cho biết những vị trí trong virus là mới so với một mẫu cũ hơn. Dữ liệu là bịa ra.

| Người | các vị trí mới |
| --- | --- |
| A | 1, 2, 3 |
| B | 1, 2, 3, 4 |
| C | 1, 5 |
| D | 1, 2, 3, 6 |
| E | 1, 5, 7 |

1. Hãy vẽ cây có ít thay đổi nhất.
2. Cây có hợp với ý tưởng rằng mỗi bệnh viện có một đợt dịch riêng không?
3. D đã làm việc một ngày ở bệnh viện 1. Cây nói gì về điều này, và nó không thể nói gì?
:::

::: exercise exr:e1-13-clock-range {level=2 kind=computation}
Hai loại ốc khác nhau ở 24 trên 1000 vị trí của một gene. Một hoá thạch cho thấy một cặp họ hàng có 30 chỗ khác nhau trên 1000 vị trí đã tách nhau ít nhất 10 triệu năm trước, và đá cho thấy lần tách ấy nhiều nhất là 15 triệu năm trước.

1. Hãy cho niên đại trẻ nhất và cổ nhất của cặp thứ nhất, với một đồng hồ chạy đều.
2. Bây giờ giả sử tốc độ ở cặp thứ nhất có thể cao hơn hoặc thấp hơn đến 20 phần trăm. Hãy cho khoảng mới.
3. Mỗi nguồn không chắc chắn trong hai nguồn làm khoảng ấy giãn ra bao nhiêu lần?
:::

::: exercise exr:e1-13-judge-headlines {level=2 kind=context}
Hãy đánh giá từng câu trích từ báo. Nói cái gì sai, và viết một câu đúng.

1. "Cá phổi là bước còn thiếu giữa cá và người."
2. "Cây di truyền cho thấy: cá mập là động vật có xương sống cổ nhất đang sống."
3. "Chim là con cháu của cá sấu."
4. "Cây cho thấy bệnh nhân đã lây cho bác sĩ của bà ấy."
:::

::: exercise exr:e1-13-add-a-fossil {level=2 kind=context}
Một hoá thạch có lông vũ, răng và một cái đuôi xương dài. Các phần mềm không được giữ lại. Mọi loài chim đang sống có lông vũ, không có răng và có đuôi ngắn. Cá sấu có răng, đuôi dài và không có lông vũ.

1. Hoá thạch nhập vào đâu trong một cây của cá sấu, gà và vịt?
2. Đặc điểm nào của nó là đặc điểm mới chung, và đặc điểm nào là đặc điểm cũ chung?
3. Hoá thạch có phải là tổ tiên của gà không? Bạn bảo vệ được những lời nào?
:::

::: exercise exr:e1-13-design-a-meat-test {level=3 kind=context}
Một thành phố hỏi cá bán dưới tên "cá ngừ" có phải là cá ngừ không. Hãy thiết kế một nghiên cứu dùng DNA và một cái cây. Hãy phát biểu câu hỏi, và cách bạn chọn cửa hàng và mẫu. Hãy nói những loài nào phải có sẵn trong cây, và nêu nhóm ngoài cùng hai đối chứng phòng sai sót trong phòng thí nghiệm. Hãy nói kết quả nào sẽ minh oan cho một cửa hàng và kết quả nào thì không. Bạn sẽ làm gì với một lát cá không nằm cạnh loài nào của cây?
:::

::: exercise exr:e1-13-repeat-it {level=3 kind=data}
Hãy lấy bộ dữ liệu `hippo-whale-genes`. Chọn lợn, bò và cá voi, với lạc đà làm nhóm ngoài. Đếm phiếu cho ba cặp trong cả hai gene. Rồi tạo các mẫu lặp lại, bằng một chương trình bảng tính hoặc bằng một đoạn mã của chính bạn, và tìm độ ủng hộ của cặp tốt nhất. So sánh nó với hai phép thử trong bài, và giải thích trong nửa trang vì sao cặp này dễ hơn hoặc khó hơn. Tuỳ chọn `--repeat` của đoạn mã trong thư mục dữ liệu cho thấy một cách làm.
:::

::: exercise exr:e1-13-museum-panel {level=3 kind=context}
Bảo tàng của bạn nhờ bạn thay bức tranh tường về cuộc diễu hành của tiến bộ. Hãy làm một tấm bảng có cây của sáu loài đang sống mà một người khách mười hai tuổi đọc được trong một phút. Hãy quyết định chọn những loài nào, xếp hàng ngọn ra sao và dùng ba nhãn nào. Viết một đoạn chữ không quá tám mươi từ. Rồi nêu hai cách đọc sai mà khách vẫn có thể mắc, và cách bạn sẽ thử tấm bảng với mười người trước khi nó được vẽ.
:::
