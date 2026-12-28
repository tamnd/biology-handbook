---
title: Vì sao không chạy nhiều phép thử t
source: content/F4-experiments-and-statistics/13-many-groups/01-why-not-many-t-tests.md
source_hash: 53a640f7
translator: agent:f4-ch13
reviewed_by: ""
---

Phép thử t của Chương 11 so sánh hai nhóm, và nó dùng tốt cho hai. Khi bạn có bốn nhóm, nước đi tự nhiên là chạy nó trên mọi cặp. Bốn nhóm làm thành sáu cặp: đối chứng với A, đối chứng với B, đối chứng với C, A với B, A với C, và B với C. Sáu phép thử nhỏ, mỗi cái bạn đã biết cách làm. Kế hoạch trông chu đáo. Nó là kế hoạch sai, và lí do đáng nhìn cho hết, vì đó là lí do phần còn lại của chương tồn tại.

Đặt một phép thử ở mức thường, sao cho khi hai nhóm thực sự giống nhau nó vẫn gọi ra một khác biệt một lần trong hai mươi. Một phần hai mươi đó là tỉ lệ báo động giả của một phép thử đơn lẻ: cơ hội kêu khác biệt khi không có cái nào. Với một phép thử đó là cơ hội bạn chấp nhận. Rắc rối bắt đầu khi bạn chạy nhiều phép thử và hỏi một câu hỏi mới của cả bộ: cơ hội ít nhất một trong chúng kêu khác biệt là bao nhiêu? Mỗi phép thử được một lần gieo xúc xắc riêng, và các lần gieo chồng chất lên.

Hãy tính cơ hội theo cách giản dị. Một phép thử lặng, tức là không gọi khác biệt nào, với cơ hội mười chín trong hai mươi, hay $0.95$. Nếu các phép thử tách rời nhau, hai cái cùng lặng với cơ hội $0.95 \times 0.95$, ba cái với $0.95$ nhân với chính nó ba lần, và cứ thế. Cơ hội ít nhất một cái không lặng là một trừ đi cơ hội tất cả đều lặng.

::: example ex:f4-13-six-tests (Cơ hội báo động giả qua sáu phép thử)
Bốn nhóm thực sự đều giống nhau cho ra sáu cặp để thử. Mỗi phép thử lặng với cơ hội $0.95$. Cả sáu cái lặng với cơ hội $0.95^6 = 0.74$. Vậy cơ hội ít nhất một trong sáu kêu khác biệt là $1 - 0.74 = 0.26$, khoảng một phần tư. Bạn đặt ra chấp nhận một rủi ro một phần hai mươi và bạn bước vào một rủi ro một phần tư mà không nhận ra.
:::

Đây là vấn đề của **so sánh bội**: khi bạn chạy nhiều phép thử trên một bộ dữ liệu, cơ hội ít nhất một cái cho ra báo động giả tăng theo số phép thử, và nó tăng nhanh. @fig:f4-13-false-alarm vẽ cái leo thang đó. Với một phép thử cơ hội là năm trong một trăm bạn đã chọn. Đến sáu phép thử nó gần một phần tư. Đến mười bốn phép thử nó quá nửa, nên một báo động giả dễ xảy ra hơn là không. Số cặp tăng nhanh hơn số nhóm, vì mỗi nhóm mới ghép cặp với mọi nhóm đã có, nên cái leo thang chỉ dốc thêm khi thêm nhóm.

::: figure fig:f4-13-false-alarm {fig=f4-13-false-alarm width=0.9 alt="Một đường cong đi lên trên hai trục: số phép thử, từ không đến hai mươi, và cơ hội có ít nhất một báo động giả, từ không đến một. Đường cong bắt đầu thấp ở một phép thử, nơi cơ hội là năm trong một trăm bạn đã chọn, leo qua khoảng một phần tư ở sáu phép thử, vượt một nửa ở gần mười bốn phép thử, và tiếp tục lên về phía một. Ba điểm được đánh dấu: một phép thử ở năm trong một trăm, sáu phép thử ở khoảng một phần tư, và mười bốn phép thử hơi quá một nửa. Một đường chấm đánh dấu mức một nửa. Càng chạy nhiều phép thử trên các nhóm giống nhau, báo động giả càng dễ xảy ra."}
Cơ hội có ít nhất một báo động giả theo số phép thử tách rời nhau, mỗi phép thử ở mức năm trong một trăm. Cơ hội là 0.05 với một phép thử, 0.26 với sáu và 0.51 với mười bốn. Đường chấm đánh dấu mức một nửa.
:::

::: check chk:f4-13-count-pairs
Bạn có năm nhóm để so sánh. Có bao nhiêu cặp nhóm để thử? Dùng quy tắc rằng $k$ nhóm làm thành $k(k-1)/2$ cặp.
:::

::: example ex:f4-13-ten-groups (Mười nhóm, bốn mươi lăm phép thử)
Mười nhóm làm thành $10 \times 9 / 2 = 45$ cặp. Nếu mười nhóm thực sự giống nhau, cả bốn mươi lăm phép thử đều lặng với cơ hội $0.95^{45} = 0.10$, nên cơ hội ít nhất một báo động giả là $1 - 0.10 = 0.90$. Chín lần trong mười bạn sẽ báo một khác biệt không có ở đó. Một kế hoạch thử mọi cặp của mười nhóm là một kế hoạch để tìm ra cái gì đó dù có hay không có cái gì thật.
:::

Bạn có thể thử cứu kế hoạch nhiều phép thử bằng cách làm mỗi phép thử khắt khe hơn, sao cho chồng phép thử vẫn chỉ mang một rủi ro một phần hai mươi giữa chúng. Ý đó đúng đắn, và nó trở lại trong @sec:after-a-significant-result như hiệu chỉnh bạn áp dụng một khi đã biết những cặp nào bạn quan tâm. Nhưng là một nước đi đầu tiên thì nó phí phạm: làm mọi phép thử khắt khe hơn ném đi khả năng thấy một khác biệt thật, và nó vẫn trả lời sáu câu hỏi nhỏ khi bạn chỉ hỏi một. Một câu hỏi là liệu các nhóm có khác nhau chút nào không. Phần tiếp theo dựng một phép thử duy nhất cho một câu hỏi đó, và nó tựa trên một ý bạn đã có từ Chương 7: phương sai.
