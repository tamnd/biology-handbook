---
title: Tìm địa chỉ của một protein
source: content/C1-cell-biology/08-the-export-route/06-the-export-route-lab.md
source_hash: 95a86578
translator: agent:vi-2027-01
reviewed_by: ""
---

Chương này nói rằng một protein có địa chỉ thì được tìm thấy dọc con đường xuất khẩu, trong lưới nội chất, bộ máy Golgi, các túi hoặc bên ngoài tế bào, còn một protein không có địa chỉ như vậy thì ở lại trong bào tương. Bạn có thể kiểm tra ý này đối với các protein thật, mà không cần kính hiển vi của riêng mình, trong Human Protein Atlas. Đây là một tập bản đồ công khai miễn phí đã nhuộm hàng ngàn protein người và ghi lại nơi mỗi protein nằm trong tế bào [@uhlen2015; @thul2017]. Công việc ở đây cần một máy tính có mạng và khoảng một giờ.

## Protein nào cư trú trên con đường?

::: lab lab:protein-places (Mỗi protein cư trú ở đâu?) {kind=data data=human-protein-atlas minutes=60}
*Câu hỏi.* Với một danh sách protein, protein nào được tìm thấy dọc con đường xuất khẩu, và protein nào ở lại trong bào tương? Các protein trên con đường có mang một trình tự tín hiệu, như chương này dự đoán, không?

*Dự đoán của bạn.* Trước khi bạn mở tập bản đồ, hãy đọc chín protein trong bảng dưới đây và công việc một dòng của chúng. Với mỗi protein, hãy viết ra nơi bạn mong nó cư trú: "trên con đường" (lưới nội chất, bộ máy Golgi, các túi hoặc được tiết ra) hoặc "bào tương". Hãy viết lí do của bạn trong ba từ.

*Bạn cần.* Một máy tính có trình duyệt web. Hãy mở Human Protein Atlas tại proteinatlas.org, và với mỗi protein hãy mở trang "Subcellular" của nó.

*Các protein.*

| Gene | Protein làm gì |
| --- | --- |
| INS | insulin, hormone của chương này |
| ALB | albumin, protein chính của huyết tương |
| CANX | calnexin, một chaperone giúp protein mới gấp |
| GOLGA2 | một protein giữ chồng túi Golgi lại với nhau |
| LAMP1 | một protein của màng lysosome |
| HEXA | một enzyme tiêu hoá của lysosome |
| GAPDH | một enzyme phân giải đường |
| ACTB | actin, một protein của bộ khung tế bào |
| TUBB | tubulin, một protein của bộ khung tế bào |

*Các bước.*

1. Với mỗi gene, hãy mở trang của nó trong tập bản đồ và tìm "vị trí dưới tế bào" (Subcellular location) mà tập bản đồ báo. Hãy chép lại đúng từng chữ.
2. Hãy xếp mỗi protein vào một nhóm: "trên con đường" hoặc "bào tương hay bộ khung". Hãy đếm xem mỗi nhóm có bao nhiêu protein.
3. Với mỗi protein, hãy tra trong một cơ sở dữ liệu như UniProt xem nó có một trình tự tín hiệu không. Hãy viết có hoặc không.
4. Hãy lập một bảng với bốn cột: gene, nơi tập bản đồ xếp nó, trên con đường hay không, có trình tự tín hiệu hay không.

*Phân tích.* Hãy so hai cột cuối. Chương này dự đoán rằng mọi protein trên con đường đều mang một trình tự tín hiệu, và rằng một protein trong bào tương hoặc trên bộ khung thì không. Bảng của bạn có khớp không? Hãy đánh dấu bất kì protein nào phá luật và viết ra cột nào làm bạn ngạc nhiên.

*Điều có thể sai.* Tập bản đồ cho vị trí chính, nhưng một số protein nằm ở nhiều hơn một nơi, nên hãy đọc cả mục, không chỉ từ đầu tiên. Một protein được tạo ra trong một loại tế bào có thể khó thấy ở một loại tế bào khác. Một thẻ thêm vào để nhuộm có thể, trong hiếm trường hợp, làm xê dịch một protein. Và một ít protein tới được một ngăn bằng một lối bên mà không có trình tự tín hiệu, nên một ngoại lệ không phá luật: hãy hỏi xem trong chín protein của bạn có bao nhiêu phần hợp với luật.

*Tiếp theo.* Hãy thêm một protein bạn tự chọn và dự đoán địa chỉ của nó trước khi nhìn. Hãy thử một thụ thể màng, như INSR, thụ thể mà insulin gắn vào. Một protein nằm trong màng sinh chất có đi theo con đường xuất khẩu không?
:::

Khuôn mẫu bạn sẽ thấy nằm trong @fig:c1-08-hpa-classes: các protein có công việc bên trong lưới nội chất, bộ máy Golgi, lysosome hoặc máu thì được nhuộm ở những nơi đó, và chúng mang một trình tự tín hiệu; các enzyme và protein bộ khung của bào tương thì được nhuộm khắp thân tế bào và không mang trình tự nào. Một protein phá quy tắc. GOLGA2 nằm ở mặt ngoài của chồng Golgi và giữ chồng đó lại với nhau. Nó được tạo ra trong bào tương và không bao giờ vào lưới nội chất, nên nó không cần một trình tự tín hiệu và không có trình tự nào [@uniprotgolga2]. Một protein khác đáng để dừng lại. Một enzyme lysosome như HEXA là một protein tan đã đi hết con đường của chương này, và nó bị rẽ sang một bên ở phía trans của bộ máy Golgi bởi thẻ mannose-6-phosphate của @sec:a-tag-for-the-lysosome. Vậy nó cư trú trên con đường, nhưng nó kết thúc bên trong tế bào, không phải bên ngoài.

::: figure fig:c1-08-hpa-classes {fig=c1-08-hpa-classes width=0.95 alt="Một lưới với một hàng cho mỗi gene trong chín gene và một cột cho mỗi nơi một protein có thể nằm: lưới nội chất, bộ máy Golgi, lysosome, màng, bên ngoài tế bào, và bào tương. Mỗi cột mang một biểu tượng nhỏ của nơi đó. Một chấm tô đánh dấu nơi tập bản đồ đặt mỗi protein, và một cột cuối có dấu tích cho protein mang một trình tự tín hiệu và dấu gạch cho protein không mang. Một đường nét đứt tách sáu protein trên con đường khỏi ba protein của bào tương và bộ khung bên dưới. Mọi protein trên con đường đều có dấu tích, trừ GOLGA2; ba protein bên dưới có dấu gạch."}
Nơi chín protein của @lab:protein-places được nhuộm, vẽ thành một lưới theo loại mà tập bản đồ cho thấy. Phía trên: sáu protein trên con đường xuất khẩu. Năm protein mang một trình tự tín hiệu; GOLGA2, protein giữ chồng Golgi từ bên ngoài, thì không. Phía dưới: ba protein của bào tương và bộ khung, không protein nào mang. Các hình ảnh thật là ảnh chụp những tế bào đã nhuộm trong tập bản đồ.
:::

::: check chk:c1-08-predict-route
Trước khi tra, bạn mong albumin, protein chính của máu, được nhuộm ở đâu bên trong một tế bào gan: trong bào tương, hay dọc con đường xuất khẩu? Hãy nói vì sao.
:::

::: check chk:c1-08-skeleton-protein
Actin được nhuộm khắp thân tế bào và không có trình tự tín hiệu. Nó rơi vào nhóm nào, và điều này có khớp với chương không?
:::
