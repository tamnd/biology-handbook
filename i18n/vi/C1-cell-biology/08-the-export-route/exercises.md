---
title: Bài tập
source: content/C1-cell-biology/08-the-export-route/exercises.md
source_hash: 719cbc3d
translator: agent:vi-2027-01
reviewed_by: ""
---

Một ngôi sao nghĩa là một bài ngắn, và ba ngôi sao nghĩa là một dự án nhỏ. Hãy viết các con số kèm đơn vị của chúng, và hỏi về mỗi kết quả: điều này có thể đúng với một tế bào sống không?

::: exercise exr:floats-out {level=1 kind=context}
Một người bạn nói: "Insulin nhỏ, nên nó chỉ cần len ra qua lớp da của tế bào." Hãy trả lời trong ba câu. Hãy nói điều gì sai, nói insulin rời đi thế nào, và nêu bước mà cuối cùng nó đi qua màng sinh chất.
:::

::: exercise exr:name-stations {level=1 kind=context}
Hãy kể tên bốn trạm của con đường xuất khẩu theo thứ tự, từ nơi insulin được tạo ra tới nơi nó rời tế bào. Bên cạnh mỗi trạm, hãy viết trong vài từ điều gì xảy ra với insulin ở đó.
:::

::: exercise exr:count-pieces {level=1 kind=computation}
Ribosome tạo ra preproinsulin, 110 amino acid. Đoạn tín hiệu là 24 amino acid, và phần C là 31.

1. Proinsulin có bao nhiêu amino acid, sau khi đoạn tín hiệu bị cắt?
2. Hormone hoàn chỉnh là phần A, 21 amino acid, và phần B, 30. Đó là bao nhiêu amino acid? Nó ít hơn proinsulin trừ đi phần C. Hãy gợi ý vài amino acid thiếu đã đi đâu.
3. Phần nào của chuỗi mà ribosome tạo ra tới được máu ở dạng hormone?
:::

::: exercise exr:travel-time {level=1 kind=computation}
Một tế bào beta là một quả cầu rộng \qty{10}{\micro m}. Một protein trong bào tương có $D = \qty{10}{\micro m^2/s}$. Dùng $t = L^2/(2D)$.

1. Protein sẽ mất bao lâu để khuếch tán qua tế bào?
2. Hành trình thật từ lưới nội chất tới một hạt mất khoảng \qty{2}{h}. Hành trình thật dài hơn thời gian khuếch tán bao nhiêu lần?
3. Trong một câu, hãy nói thời gian thừa ra dành cho việc gì.
:::

::: exercise exr:grain-volume {level=2 kind=computation}
Hãy coi một hạt dự trữ insulin là một quả cầu rộng \qty{250}{nm}, và lõi đặc của nó là một quả cầu rộng \qty{200}{nm}.

1. Hãy tính thể tích của cả hạt và của lõi.
2. Lõi đặc chiếm phần nào trong thể tích của hạt?
3. Khoảng không giữa lõi và màng hạt chứa C-peptide và dịch. Câu trả lời của bạn có hợp với hình ảnh một hạt phần lớn là một tinh thể rắn với một lớp vỏ mỏng dịch không?
:::

::: exercise exr:grains-per-cell {level=2 kind=estimation}
Một tế bào beta giữ khoảng \qty{10000}{} hạt insulin, và mỗi hạt chứa khoảng 60,000 phân tử insulin.

1. Tế bào giữ trong kho khoảng bao nhiêu phân tử insulin?
2. Sau một bữa ăn, tế bào phóng thích khoảng \qty{1e7}{} phân tử. Đó là phần nào của kho?
3. Hãy nói vì sao một tế bào phải đáp trong vòng một phút lại giữ một kho, thay vì tạo hormone mới cho mỗi bữa ăn. Hãy dùng một con số từ Chương 2 hoặc từ chương này.
:::

::: exercise exr:copii-vs-granule {level=2 kind=computation}
Một túi vận chuyển COPII rộng khoảng \qty{70}{nm}, và một hạt tiết rộng khoảng \qty{250}{nm}.

1. Hạt rộng gấp túi bao nhiêu lần?
2. Xét theo thể tích, bao nhiêu túi COPII sẽ lấp đầy một hạt? Hãy coi cả hai là quả cầu.
3. Sự khác nhau về kích thước nói với bạn điều gì về công việc của mỗi loại: một phương tiện cho một chặng ngắn, hay một kho?
:::

::: exercise exr:sorting-table {level=2 kind=data}
Đây là những kết quả bịa cho một phép thử phân loại giống @ev:sorting. Mỗi con số là phần của một enzyme lysosome mà tế bào giữ lại bên trong, thay vì gửi ra ngoài.

| Tế bào | Có thêm thẻ mannose-6-phosphate? | Có thụ thể? | Phần giữ lại bên trong |
| --- | --- | --- | --- |
| A | có | có | 90 phần trăm |
| B | có | không | 12 phần trăm |
| C | không | có | 10 phần trăm |

1. Tế bào nào giống một tế bào bình thường? Tế bào nào giống một tế bào trong bệnh I-cell?
2. Hãy so A và B. Cặp này cho thấy điều gì về thụ thể?
3. Hãy so A và C. Cặp này cho thấy điều gì về chiếc thẻ?
4. Một học sinh nói tế bào C giữ ít bên trong vì các thụ thể của nó bị hỏng. Đó có phải lí do không? Hãy nói vì sao có hoặc vì sao không.
:::

::: exercise exr:default-out {level=2 kind=context}
Một tế bào tạo ra một enzyme lysosome, nhưng một lỗi ngăn thẻ mannose-6-phosphate được thêm vào riêng enzyme này. Phần còn lại của tế bào hoạt động.

1. Enzyme này kết thúc ở đâu, và vì sao?
2. Bản thân enzyme hoạt động tốt. Lysosome có được sự giúp đỡ của enzyme này không? Hãy giải thích.
3. Điều này giống bệnh I-cell thế nào, và nhẹ hơn thế nào?
:::

::: exercise exr:two-secretions {level=2 kind=context}
Hãy xếp mỗi protein dưới đây vào sự tiết có điều hoà hoặc sự tiết liên tục, và nêu lí do của bạn trong vài từ.

1. Insulin từ một tế bào beta.
2. Một protein của mạng lưới quanh tế bào, được tạo ra và gửi ra ngoài với tốc độ đều.
3. Một enzyme tiêu hoá được dự trữ trong một tế bào tuyến và chỉ phóng thích khi thức ăn tới.
:::

::: exercise exr:conversion-clock {level=3 kind=data}
Hãy dùng các thời gian đo được của @ev:the-journey: vùng Golgi được tới trong khoảng \qty{30}{min}, một hạt trong khoảng \qty{2}{h}, và nhát cắt từ proinsulin thành insulin hoàn tất trong khoảng \qty{3}{h}.

1. Bước từ vùng Golgi tới một hạt mất bao lâu, theo các con số này?
2. Nhát cắt thành insulin hoàn tất khoảng một giờ sau khi một hạt hình thành. Điều này nói với bạn điều gì về nơi nhát cắt được thực hiện?
3. Một loại thuốc chỉ làm chậm sự đi qua chồng túi Golgi. Thời gian nào trong ba thời gian sẽ thay đổi nhiều nhất, và thời gian nào ít nhất? Hãy nói vì sao.
:::

::: exercise exr:hpa-lookup {level=3 kind=data}
Hãy mở Human Protein Atlas, như trong @lab:protein-places. Hãy chọn ba protein không có trong bảng của phần thực hành: một protein bạn mong ở trên con đường xuất khẩu, một protein bạn mong ở trong bào tương, và một protein bạn không chắc.

1. Hãy viết dự đoán của bạn cho mỗi protein trước khi nhìn.
2. Hãy tra vị trí dưới tế bào của mỗi protein, và xem nó có một trình tự tín hiệu không.
3. Với mỗi protein, hãy nói kết quả có khớp với luật rằng các protein trên con đường mang một trình tự tín hiệu không. Hãy báo bất kì protein nào phá luật, và gợi ý vì sao chúng có thể như vậy.
:::

::: exercise exr:misfold-stress {level=3 kind=context}
Một thay đổi trong gene insulin tạo ra một proinsulin không gấp được. Hãy lần theo chuỗi sự kiện, và nói to từng mắt xích.

1. Khâu kiểm tra chất lượng của @prin:quality-check làm gì với proinsulin này?
2. Cái gì chất đống, và ở đâu?
3. Hãy nêu tên tiếng chuông báo động của tế bào đáp lại một gánh nặng lớn protein chưa gấp, và tập mà bạn học về nó.
4. Vì sao tế bào beta có thể tạo ra quá ít insulin vì vậy, dù gene vẫn được đọc?
:::

::: exercise exr:insulin-per-day {level=3 kind=estimation}
Một người lớn khoẻ mạnh tiết khoảng 30 đơn vị insulin mỗi ngày, trong đó một đơn vị lâm sàng là khoảng \qty{35}{\micro g}. Khối lượng mol của insulin là khoảng \qty{5800}{g/mol}.

1. Hãy ước lượng số phân tử insulin tiết ra trong một ngày. Hãy dùng rằng một mol là $6.0 \times 10^{23}$ phân tử.
2. Nếu một hạt chứa khoảng 60,000 phân tử, thì đó là bao nhiêu hạt trong một ngày?
3. Tuyến tuỵ có bậc một triệu tiểu đảo, mỗi tiểu đảo có vài ngàn tế bào beta. Số hạt mỗi tế bào mỗi ngày có hợp lí so với một kho khoảng 10,000 hạt không? Hãy nói bạn giả định gì.
:::
