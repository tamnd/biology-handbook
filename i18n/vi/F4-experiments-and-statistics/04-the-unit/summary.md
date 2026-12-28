---
title: Tóm tắt
source: content/F4-experiments-and-statistics/04-the-unit/summary.md
source_hash: 58980080
translator: agent:f4-ch04
reviewed_by: ""
---

- Đơn vị thí nghiệm là thứ nhỏ nhất bạn cho một xử lí trên quyền riêng của nó, thứ tự do biến thiên từ cái này sang cái kế một khi xử lí đã đặt (@sec:what-gets-the-treatment). Hãy giữ nó tách khỏi thứ bạn đo: trong nghiên cứu chuột đơn vị là con chuột và thứ được đo là tế bào. Đơn vị tùy vào cách bạn cho xử lí, không tùy vào xử lí là gì.
- Một lần lặp đến theo hai loại (@sec:biological-and-technical). Một lần lặp sinh học là một đơn vị độc lập mới, một lần rút mới từ sự biến thiên bạn quan tâm. Một lần lặp kĩ thuật là một lần nhìn lại một đơn vị, một lần nhìn mới vào một lần rút cũ. Chỉ lần lặp sinh học làm tăng n mà sự chắc chắn của bạn dựa trên; lần lặp kĩ thuật làm vững giá trị của mỗi đơn vị và không hơn.
- Giả lặp là đếm các lần nhìn lại một đơn vị như thể chúng là những đơn vị độc lập (@sec:the-common-fault). Nó mặc một áo lồng nhau, một áo lặp lại và một áo dùng chung, và một khảo sát tìm thấy nó ở gần một nửa một mẫu các nghiên cứu [@lazic2018]. Nó làm n lớn hơn, các thanh sai số ngắn hơn và giá trị p nhỏ hơn, trong khi sinh học đứng yên.
- Đếm các lần nhìn đánh lừa bạn vì các lần nhìn vào một đơn vị thì giống nhau (@sec:why-it-fools-you). Với tương quan r bên trong một đơn vị, độ tản của một trung bình của m lần nhìn mang thừa số $1 + (m-1)r$, nên một khi r trên 0 các lần nhìn thêm giúp ít đi dần. Số lần rút mới mà dữ liệu của bạn đáng giá, cỡ mẫu hữu hiệu, là số đơn vị, không phải số lần nhìn.
- Cách chữa là hai bước: làm một con số cho mỗi đơn vị trước, rồi so sánh các đơn vị (@sec:doing-it-right). Phép đếm là số đơn vị, thanh sai số được dựng từ chúng, và nó rộng một cách trung thực cho một nghiên cứu nhỏ. Để mua thêm sự chắc chắn, thêm đơn vị, không thêm lần nhìn.

@fig:f4-04-summary đặt chương lên một bức tranh.

::: figure fig:f4-04-summary {fig=f4-04-summary width=1 alt="Một bức tranh đơn về đơn vị. Ngang qua đỉnh một dòng ghi đếm đơn vị, không đếm lần nhìn. Bên trái, ba con chuột, mỗi con với một đám chấm tế bào bên cạnh, được ngoặc thành ba đơn vị, mỗi đơn vị nhiều lần nhìn. Một mũi tên sang phải, ghi bước một, một con số mỗi đơn vị, biến mỗi con chuột thành một chấm đơn. Ở giữa ba chấm của các con chuột được xử lí đứng thành một cột và ba chấm của các con chuột giả dược thành một cột thứ hai, mỗi cột có trung bình của nó và một thanh sai số rộng bên cạnh. Một dấu ngoặc dưới chúng ghi bước hai, so sánh các đơn vị, n bằng ba mỗi bên, thanh sai số rộng trung thực. Bên phải, sau một đường nét đứt, một tam giác cảnh báo đánh dấu nhánh sai, nơi các chấm tế bào đổ vào một đống và gộp thành ba trăm, vẽ với một thanh sai số hẹp giả và ghi chú thanh sai số nói dối. Một dòng ở chân ghi độ tản là độ tản của đơn vị."}
Chương trong một bức tranh. Hãy che các nhãn và nói, với bên trái, đơn vị là gì và một lần nhìn là gì; với ở giữa, hai bước của cách chữa và vì sao n là ba; và với cảnh báo, phép đếm gộp làm gì với thanh sai số và vì sao thanh nói dối.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| đơn vị thí nghiệm | @sec:what-gets-the-treatment |
| lần lặp | @sec:biological-and-technical |
| giả lặp | @sec:the-common-fault |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $m$ | số lần nhìn lấy ở một đơn vị | @sec:why-it-fools-you |
| $r$ | tương quan bên trong một đơn vị, hai lần nhìn vào nó giống nhau đến đâu | @sec:why-it-fools-you |
| $\sigma^2$ | phương sai của một phép đo đơn | @sec:why-it-fools-you |

## Nhớ lại

Hãy đóng sách và trả lời ra giấy. Hai câu cuối đi ngược về các chương trước và tiến tới trong tập này.

::: check chk:f4-04-recall
1. Đơn vị thí nghiệm là gì, và nó khác thứ bạn đo thế nào?
2. Hãy cho khác biệt giữa một lần lặp sinh học và một lần lặp kĩ thuật trong một câu mỗi loại.
3. Giả lặp là gì, và hãy gọi tên ba áo thường gặp của nó.
4. Vì sao gộp các lần nhìn làm co thanh sai số khi sinh học không đổi?
5. Hãy viết hai bước phân tích một nghiên cứu lồng nhau theo cách đúng.
6. Một nghiên cứu đo 100 tế bào từ mỗi con trong 3 con chuột. n trung thực là bao nhiêu, và 300 đếm cái gì? (Chương này.)
7. Trong thừa số $1 + (m-1)r$, cái lợi từ các lần nhìn thêm xảy ra gì khi r lên tới 1? (Chương này.)
8. Bạn muốn thêm sự chắc chắn từ một nghiên cứu nhỏ. Bạn nên lấy thêm lần nhìn mỗi đơn vị hay chạy thêm đơn vị, và vì sao? (Chương này, và Chương 15.)
:::
