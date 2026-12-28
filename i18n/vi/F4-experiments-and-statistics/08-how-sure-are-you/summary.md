---
title: Tóm tắt
source: content/F4-experiments-and-statistics/08-how-sure-are-you/summary.md
source_hash: 1fe264a8
translator: agent:f4-ch08
reviewed_by: ""
---

- Có hai kiểu độ tản, và giữ chúng tách nhau là cốt lõi của chương (@sec:two-kinds-of-spread). Độ tản của dữ liệu là độ lệch chuẩn, một sự thật về các cá thể mà một mẫu lớn hơn không làm nhỏ lại. Độ tản của trung bình là mức trung bình mẫu sẽ nhảy từ mẫu này sang mẫu khác, và nó có nhỏ lại khi mẫu lớn lên.
- Độ tản của trung bình là sai số chuẩn, độ lệch chuẩn trên căn của cỡ mẫu, $\mathrm{SE} = s / \sqrt{n}$ (@def:f4-08-standard-error). Nó giảm theo căn của cỡ mẫu, nên để giảm một nửa nó bạn phải tăng mẫu gấp bốn. Cái $n$ là số đơn vị độc lập, không phải số lần đọc.
- Một khoảng tin cậy vươn khoảng hai sai số chuẩn mỗi bên trung bình, $\bar{x} \pm t\,\mathrm{SE}$, và cho một dải chứa trung bình thật một phần đã nêu của thời gian (@def:f4-08-confidence-interval). Một độ tản rộng hơn, một mẫu nhỏ hơn, hay một mức cao hơn, mỗi cái làm nó rộng ra.
- Con số 95 phần trăm là độ phủ của phương pháp, phần các khoảng như vậy bắt được trung bình thật qua nhiều mẫu, không phải một khả năng cho một khoảng bạn đang cầm (@sec:what-the-interval-means). Trung bình thật là cố định, nên không có khả năng nào gắn với một khoảng đơn lẻ một khi mẫu đã rút.
- Mọi thanh sai số trong một hình phải nói trong chú thích của nó rằng nó là gì, vì độ lệch chuẩn, sai số chuẩn và một khoảng tin cậy trông giống nhau và nghĩa những thứ khác nhau (@def:f4-08-error-bar-rule). Một thanh không có nhãn thì không đọc được.

@fig:f4-08-summary đặt chương lên một bức tranh.

::: figure fig:f4-08-summary {fig=f4-08-summary width=1 alt="Một bức tranh đơn trong ba dải. Dải trên cho thấy một đường cong rộng của các đơn vị riêng lẻ mang nhãn độ lệch chuẩn, độ tản của dữ liệu, với một ghi chú nó không nhỏ lại theo cỡ mẫu. Dải giữa cho thấy một đường cong hẹp của các trung bình mang nhãn sai số chuẩn bằng s trên căn n, với một ghi chú nó nhỏ lại khi mẫu lớn lên. Dải dưới cho thấy một trung bình với một dấu ngoặc mỗi bên mang nhãn khoảng tin cậy, trung bình cộng trừ khoảng hai sai số chuẩn, phía trên một chồng dấu ngoặc nhỏ quanh một đường trung bình thật với ghi chú 95 trong 100 bắt được trung bình. Một băng chữ ngang chân viết đặt tên cho mọi thanh sai số."}
Chương trong một bức tranh. Che các nhãn và nói, với dải trên, độ lệch chuẩn đo gì và vì sao một mẫu lớn hơn không làm nó nhỏ lại; với dải giữa, sai số chuẩn được dựng thế nào và vì sao nó có nhỏ lại; và với dải dưới, khoảng là gì và 95 phần trăm hứa gì.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| sai số chuẩn | @sec:the-standard-error |
| khoảng tin cậy | @sec:the-confidence-interval |

## Ký hiệu

| Ký hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{SE}$ | sai số chuẩn của một trung bình | @sec:the-standard-error |
| $s$ | độ lệch chuẩn của một mẫu | @sec:two-kinds-of-spread |
| $n$ | số đơn vị độc lập trong một mẫu | @sec:the-standard-error |
| $\bar{x}$ | trung bình của một mẫu | @sec:the-confidence-interval |

## Nhớ lại

Gấp sách và trả lời ra giấy. Hai câu đầu quay lại trong quyển này.

::: check chk:f4-08-recall
1. Khác biệt giữa độ tản của dữ liệu và độ tản của trung bình là gì, và cái nào thì một mẫu lớn hơn làm nhỏ lại? (Chương này, và Chương 7.)
2. Viết công thức cho sai số chuẩn của một trung bình bằng lời.
3. Vì sao sai số chuẩn giảm theo căn của cỡ mẫu chứ không theo chính cỡ mẫu?
4. Một khoảng tin cậy cho một trung bình là gì?
5. Một khoảng tin cậy 95 phần trăm được báo cáo. Con số 95 phần trăm hứa gì, và nó không hứa gì?
6. Chú thích của mọi hình có thanh sai số phải nói gì?
7. Nếu bạn đo một con vật một trăm lần, cái $n$ trong sai số chuẩn của trung bình qua các con vật là bao nhiêu? (Chương này, và Chương 4.)
:::
