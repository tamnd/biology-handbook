---
title: Tên và số
source: content/F6-programming-for-biologists/02-names-and-numbers/index.md
source_hash: "2f35394a"
translator: agent:f6-ch02
reviewed_by: ""
---

::: figure fig:f6-02-opening-plate {fig=f6-02-opening-plate width=1 alt="Một con chim cánh cụt Adélie nằm trong túi treo dưới cân lò xo, cạnh cuốn sổ ghi 3800. Mũi tên dẫn tới bốn chiếc hộp có tên chứa N1A2, 3800, 186 và 39.5."}
Một con chim trên băng, và cũng con chim ấy trong bộ nhớ của máy. Trong sổ chỉ có một con số trơ trọi. Trong bộ nhớ, mỗi giá trị nằm trong một chiếc hộp có tên. Bốn giá trị này là của một con chim cánh cụt Adélie cái.
:::

Tháng 11 năm 2007, trên đảo Torgersen, gần bờ châu Nam Cực. Hai người vừa nhấc một con chim cánh cụt Adélie (*Pygoscelis adeliae*) ra khỏi tổ. Một người cho nó vào túi rồi treo túi lên cân. Người kia cầm bút chì trong chiếc găng tay lạnh cóng và ghi. Họ đo một bên cánh, đo mỏ, rồi trả chim về tổ. Trong bảng của nghiên cứu, nó là con chim N1A2, con trưởng thành thứ hai ở tổ số 1 [@gorman2014]. Một trong các con số của nó là 3800.

Bây giờ hãy che cái bảng đi và nhìn số 3800 đứng một mình. Đó là khối lượng của con chim hay độ sâu của một lần lặn? Nó tính bằng g hay bằng ounce? Người cân đã trừ chiếc túi chưa? Hai người trên băng thì biết. Máy thì không hình dung ra con chim cánh cụt nào. Nó cộng 3800 với chiều dài của cánh mà không kêu một tiếng, rồi in tổng ra.

Nhà sinh học sống với những con số có ý nghĩa. Máy giữ những con số không có ý nghĩa gì, trừ khi bạn nói chúng là gì. Vậy làm sao đưa một con số cho máy mà một năm sau vẫn biết nó từng là cái gì?

## Mục tiêu

Sau chương này bạn có thể:

- giữ một giá trị dưới một cái tên trong chương trình, thay đổi nó, và nói mỗi chiếc hộp của bộ nhớ chứa gì sau từng dòng;
- chọn kiểu cho một số đếm, một số đo, một đoạn văn bản, và một câu trả lời đúng hoặc sai, rồi đoán trước phép chia làm gì với từng kiểu;
- đặt đơn vị vào tên của mỗi đại lượng, và dùng đơn vị để tìm ra một công thức sai;
- nói vì sao trong máy `0.1 + 0.2` lớn hơn `0.3` một chút, và so sánh hai số đo bằng một dung sai;
- nhận ra một con số đã lớn quá chiếc hộp của nó, và chọn một chiếc hộp đủ lớn.

## Bạn đã sẵn sàng chưa?

Các câu hỏi này lấy từ Chương 1 và Tập F4. Câu trả lời nằm ở đầu phần lời giải.

::: check chk:f6-02-ready
1. Máy thực hiện các dòng nằm giữa hai dấu ngoặc nhọn của `func main() {` và `}` theo thứ tự nào? (Chương 1.)
2. Các con số trong `./main.go:7:2:` ở đầu một thông báo lỗi cho bạn biết gì? (Chương 1.)
3. Một chương trình chạy mà không có thông báo lỗi nào. Điều đó có chứng tỏ câu trả lời của nó đúng không? (Chương 1.)
4. Một chiếc cân có vạch chia cách nhau \qty{50}{g}. Nó có phân biệt được con chim \qty{3800}{g} với con chim \qty{3810}{g} không? (Tập F4.)
5. Bạn tính trung bình của ba con số như thế nào? (Tập F4.)
:::

## Bản đồ của chương

@fig:f6-02-chapter-map cho thấy sáu trạm. Ở hai trạm cuối, máy và phép tính trên giấy rẽ sang hai lối.

::: figure fig:f6-02-chapter-map {fig=f6-02-chapter-map width=1 alt="Con đường có sáu trạm: chiếc hộp có tên, trứng và thước kẻ, chiếc thẻ, bình nuôi và thìa, mũi tên nằm giữa hai vạch, chiếc hộp bị tràn."}
Sáu trạm, mỗi trạm ứng với một trong sáu mục đầu của chương.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Bạn gieo 20 hạt và 17 hạt nảy mầm. Một chương trình chia 17 cho 20 rồi in kết quả. Nó in ra gì?
2. Một vi khuẩn thành hai, hai thành bốn, và một chương trình cứ nhân đôi số đếm mãi. Khi số đếm lớn quá chỗ của nó trong bộ nhớ, chương trình sẽ in ra gì: một thông báo lỗi, con số lớn nhất còn vừa, hay một thứ khác?

Câu trả lời nằm ở mục thứ hai và mục thứ sáu.
