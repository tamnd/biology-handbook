---
title: Bạn chắc đến đâu
source: content/F4-experiments-and-statistics/08-how-sure-are-you/index.md
source_hash: 16e3bffd
translator: agent:f4-ch08
reviewed_by: ""
---

::: figure fig:f4-08-opening-plate {fig=f4-08-opening-plate width=1 alt="Hai đường cong hình chuông vẽ trên cùng một thang ngang của chiều dài lá tính bằng xentimét, cả hai cùng tâm trên một vạch. Đường cong rộng và thấp mang nhãn độ tản của các lá riêng lẻ, và một ghi chú nói đây là độ lệch chuẩn và một mẫu lớn hơn không làm nó nhỏ lại. Đường cong hẹp và cao mang nhãn độ tản của trung bình mẫu, và một ghi chú nói đây là sai số chuẩn và nó nhỏ lại khi mẫu lớn lên. Một dấu ngoặc dưới đường cong rộng trải nhiều xentimét, còn một dấu ngoặc ngắn hơn nhiều dưới đường cong hẹp chỉ trải một phần nhỏ của một xentimét. Một chú thích viết một bên đo các lá, bên kia đo mức bạn biết trung bình của chúng."}
Hai kiểu độ tản trên cùng một thang. Các con số được đặt ra cho chương này. Đường cong rộng là độ tản của các lá riêng lẻ, mà một mẫu lớn hơn không làm nhỏ lại. Đường cong hẹp là độ tản của trung bình mẫu, mà có nhỏ lại khi mẫu lớn lên. Chương này nói về cách phân biệt hai cái và cách nói bạn chắc đến đâu về một trung bình.
:::

Bạn đã đo một mẫu và tính được trung bình của nó. Trung bình của bốn mươi lá của bạn là \qty{6.2}{cm}. Giờ đến câu hỏi mà cả nghiên cứu xoay quanh: bạn chắc đến đâu? Nếu bạn đã hái bốn mươi lá khác từ cùng cái cây, bạn sẽ được một trung bình khác, cao hoặc thấp hơn \qty{6.2}{cm} một chút. Trung bình thật của tất cả lá trên cây là một con số cố định mà bạn không thấy được, còn \qty{6.2}{cm} của bạn là một ước đoán nó, làm từ một mẫu. Chương này đo mức tốt của ước đoán ấy.

Mấu chốt là giữ hai kiểu độ tản tách nhau. Một là độ tản của chính các lá, mà bạn đã gặp ở chương trước dưới tên độ lệch chuẩn. Các lá khác nhau, và một mẫu lớn hơn không làm chúng khác nhau ít đi. Cái kia là độ tản của trung bình, mức mà trung bình mẫu của bạn sẽ nhảy quanh nếu bạn rút mẫu lần này qua lần khác. Độ tản thứ hai này có nhỏ lại khi mẫu lớn lên, và nó là cái trả lời cho câu bạn chắc đến đâu. Hai cái trông giống nhau trên trang giấy, và các nhà sinh học lẫn chúng suốt, nên chương này kết bằng một quy tắc chắc chắn về thanh sai số.

Đến cuối chương bạn có thể biến trung bình và độ tản của dữ liệu thành một phát biểu mà người đọc tin được: trung bình là \qty{6.2}{cm}, và trung bình thật nằm, nhiều khả năng, trong một khoảng đã nêu quanh nó. Bạn có thể vẽ khoảng đó, đọc một khoảng người khác vẽ, và nói nó hứa gì và không hứa gì.

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt độ tản của dữ liệu với độ tản của trung bình, và nói cái nào thì một mẫu lớn hơn làm nhỏ lại;
- tính sai số chuẩn của một trung bình từ độ lệch chuẩn và cỡ mẫu, và nói vì sao nó giảm theo căn của cỡ mẫu;
- dựng một khoảng tin cậy cho một trung bình và đọc một khoảng được vẽ cho bạn;
- nói một khoảng tin cậy 95 phần trăm khẳng định gì và không khẳng định gì, và tránh cách đọc sai thường gặp;
- phát biểu từng thanh sai số trong một hình nghĩa là gì, và đòi hỏi mọi chú thích phải nói rõ.

## Bạn đã sẵn sàng chưa?

Trả lời năm câu này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ nêu sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f4-08-ready
1. Độ lệch chuẩn của một tập đo là gì, nói bằng lời? (Chương 7.)
2. Một mẫu lá có chiều dài trung bình \qty{6.2}{cm}. Trung bình cho bạn biết gì, và nó bỏ sót gì? (Chương 7.)
3. Căn bậc hai của 100 là bao nhiêu, và của 4? (Toán phổ thông.)
4. Vì sao một mẫu lớn hơn cho ước đoán sự thật tốt hơn một mẫu nhỏ hơn? (Chương 5.)
5. Một đơn vị là thứ bạn gán một can thiệp cho và tự nó biến thiên. Nếu bạn đo một lá mười lần, đó là bao nhiêu đơn vị? (Chương 4.)
:::

## Bản đồ của chương

Lối đi qua chương ở @fig:f4-08-chapter-map. Chặng đầu vạch ranh giới giữa hai độ tản. Hai chặng sau dựng sai số chuẩn và khoảng tin cậy. Chặng thứ tư nói khoảng nghĩa là gì, và chặng cuối đặt ra quy tắc cho thanh sai số.

::: figure fig:f4-08-chapter-map {fig=f4-08-chapter-map width=0.9 alt="Một lối đi với năm chặng, từ trái sang phải, mỗi chặng có một con số và một biểu tượng nhỏ. Một, hai kiểu độ tản, một đường cong rộng bên cạnh một đường cong hẹp. Hai, sai số chuẩn, một đường cong hẹp nhỏ lại khi một chồng mẫu lớn lên. Ba, khoảng tin cậy, một trung bình với một dấu ngoặc mỗi bên. Bốn, khoảng nghĩa là gì, một hàng dấu ngoặc với một cái trượt vạch trung bình thật. Năm, mọi thanh sai số nói nó là gì, một thanh với một nhãn ghi SE. Chặng đầu tách hai độ tản, hai chặng sau dựng các công cụ, và hai chặng cuối phòng việc đọc sai chúng."}
Năm chặng, theo thứ tự bạn gặp. Bạn tách hai độ tản ở @sec:two-kinds-of-spread, dựng sai số chuẩn ở @sec:the-standard-error, dựng khoảng tin cậy ở @sec:the-confidence-interval, đọc nghĩa của nó ở @sec:what-the-interval-means, và gặp quy tắc cho thanh sai số ở @sec:every-error-bar-says-what-it-is.
:::

## Dự đoán

Viết câu trả lời cho hai câu này ra giấy trước khi đọc tiếp, và giữ tờ giấy.

1. Bạn đo chiều dài của 10 lá rồi của 1000 lá từ cùng một cây. Ở mẫu nào độ tản của các lá riêng lẻ lớn hơn, hay chúng xấp xỉ bằng nhau? Ở mẫu nào ước đoán của bạn về trung bình thật tốt hơn?
2. Hai nhóm đo cùng một đại lượng. Nhóm A báo cáo một trung bình với một thanh sai số vươn \qty{1}{cm} mỗi bên. Nhóm B báo cáo một trung bình với một thanh sai số vươn \qty{0.2}{cm} mỗi bên. Bạn có nói được nhóm nào chắc hơn về trung bình của nó không? Bạn cần biết gì trước đã?

@sec:two-kinds-of-spread trả lời câu đầu, và @sec:every-error-bar-says-what-it-is trả lời câu thứ hai.
