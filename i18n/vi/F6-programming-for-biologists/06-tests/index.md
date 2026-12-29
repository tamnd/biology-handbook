---
title: Kiểm thử
source: content/F6-programming-for-biologists/06-tests/index.md
source_hash: "a8832468"
translator: agent:f6-ch06
reviewed_by: ""
---

::: figure fig:f6-06-opening-plate {fig=f6-06-opening-plate width=1 alt="Hai hình vẽ cùng một protein ở hai bên một đường đứt nét. Bên trái, một chuỗi cuộn đi lên thành vòng xoắn phải trong một đám mây nhạt, với một nhánh ở phía dưới bên trái. Bên phải là ảnh trong gương của nó: vòng xoắn quay trái, và nhánh nằm ở phía dưới bên phải. Hình bên trái ghi phân tử, hình bên phải ghi ảnh trong gương."}
Một vòng xoắn của protein và ảnh trong gương của nó, vẽ phác, không theo tỉ lệ. Các vòng xoắn của protein quay phải. Một dấu sai trong chương trình đã biến bức hình của phân tử thành ảnh trong gương, và trên màn hình không có gì báo điều đó.
:::

Ở Chương 4, Hàm, một chương trình nhỏ đã đổi một cái dấu, và năm bài báo về những chiếc bơm của vi khuẩn phải rút lại. Còn một câu hỏi bỏ ngỏ: làm sao có thể nhìn ra lỗi ấy?

Một trong những chiếc bơm đó là MsbA. Nó nằm ở màng trong của vi khuẩn đường ruột *Escherichia coli* và chuyển các phân tử chất béo từ mặt này sang mặt kia. Thứ mà chương trình cho ra là ảnh trong gương của phân tử, như ở @fig:f6-06-opening-plate. Chương trình chạy mà không báo gì, và kết quả trông cũng giống một protein. Suốt năm năm, các nhóm khác cố khớp số đo của mình với nó, và nhiều khi không khớp được [@petsko2007]. Lỗi chỉ lộ ra khi hai nhà nghiên cứu ở Zürich công bố cấu trúc của một họ hàng của MsbA [@dawson2006; @miller2006; @changretraction2006].

Đó là một nhầm lẫn không cố ý. Chỉ thiếu một việc: một lần chạy thử với một phân tử đã biết trước hình dạng. Với một protein quen thuộc, ảnh trong gương sẽ đập ngay vào mắt.

Rồi sẽ có ngày một chương trình nhỏ như thế là của bạn. Làm sao bạn biết nó đúng?

## Mục tiêu

Sau chương này bạn có thể:

- viết một bài kiểm thử so kết quả của một hàm với đáp số bạn đã tính tay, rồi chạy nó bằng `go test`;
- viết bài kiểm thử trước khi viết hàm, và nhờ nó tìm ra hàm phải làm gì;
- chọn các trường hợp cho một bảng kiểm thử: trường hợp thường gặp, các mép, và những gì hàm phải từ chối;
- tìm một lỗi theo từng bước nhỏ, với trường hợp hỏng nhỏ nhất và một lần nhìn vào khoảng giữa;
- phát biểu một quy tắc đúng cho mọi đầu vào, rồi để máy thử nó hàng nghìn lần;
- nói được một bài kiểm thử đã đạt không cho biết điều gì.

## Bạn đã sẵn sàng chưa?

Các câu hỏi này lấy từ những chương trước của tập này. Đáp án ở phần đầu của lời giải.

::: check chk:f6-06-ready
1. `share, err := gcFraction("GGGCGGNGACCT")` đặt gì vào hai ô của nó? (Chương 4, Hàm.)
2. Vì sao hỏi hai số kiểu `float64` có bằng nhau không bằng `==` lại là một việc nhiều rủi ro? (Chương 2, Tên và số.)
3. Một *slice* chứa các *struct*. Bạn đi qua từng cái một bằng cách nào? (Chương 5, Nhiều thứ cùng lúc.)
:::

## Bản đồ của chương

@fig:f6-06-chapter-map vẽ đường đi.

::: figure fig:f6-06-chapter-map {fig=f6-06-chapter-map width=1 alt="Một con đường uốn lượn với sáu trạm có đánh số, mỗi trạm một bức vẽ nhỏ. Một, đáp số đã biết: chiếc cân với quả cân. Hai, kiểm thử trước: một cây ngô non cạnh tờ giấy trắng. Ba, bảng trường hợp: tấm thẻ có các hàng và dấu kiểm. Bốn, kiểm thử hỏng: con bướm đêm dưới kính lúp. Năm, quy tắc chung: ba chấm nối thành tam giác. Sáu, điều còn sót: một hàng chữ cái kết thúc bằng những chữ thường."}
Sáu trạm. Bạn so một chương trình với đáp số đã biết ở @sec:a-known-answer-first, viết bài kiểm thử trước mã ở @sec:the-test-before-the-code, và gom các trường hợp ở @sec:a-table-of-test-cases. Bạn đi tìm một lỗi ở @sec:when-a-test-fails, thử một quy tắc ở @sec:a-rule-for-every-input, và xem các giới hạn ở @sec:what-tests-cannot-show.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một hàm phải cho biết tỉ lệ G và C trong một đoạn DNA. Vì gõ nhầm, nó đếm G và A. Bạn kiểm thử nó với đoạn TCGA. Bài kiểm thử có báo hỏng không?
2. Cây ngô chỉ lớn khi trời ấm hơn \qty{10}{°C}. Một đêm có \qty{4}{°C}, và ban ngày sau đó có \qty{20}{°C}. Tính trung bình cả đêm lẫn ngày, cây nhận được bao nhiêu độ ấm trên mức \qty{10}{°C}?

@sec:a-table-of-test-cases trả lời câu thứ nhất. @sec:the-test-before-the-code trả lời câu thứ hai, và cho thấy ngay cả những người cẩn thận cũng đã đưa ra hai đáp số.
