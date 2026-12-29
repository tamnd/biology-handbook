---
title: Từng tế bào một
source: content/F7-laboratory-methods/15-one-cell-at-a-time/index.md
source_hash: "70fbcd7c"
translator: agent:f7-ch15
reviewed_by: ""
---

::: figure fig:f7-15-opening-plate {fig=f7-15-opening-plate width=1 alt="Bên trái là một bình có mười hai tế bào nấm men, sáu tế bào xanh và sáu tế bào nhạt màu. Một mũi tên dẫn đến một máy đo chỉ số 505. Bên phải là biểu đồ ánh sáng của từng tế bào trên thang từ 1 đến 10 000. Biểu đồ có hai đỉnh, một ở 10 và một ở 1 000. Một vạch đứt ở 505 nằm nơi không có tế bào nào."}
Một bình nấm men, được đo theo hai cách. Máy đo cho một con số chung cho mọi tế bào. Biểu đồ bên phải dành cho mỗi tế bào một chỗ riêng. Đây là hình vẽ với số liệu tự đặt.
:::

Trong nước của một bình nấm men có một loại đường mới, galactose. Tế bào nào bật các gene dùng loại đường này thì cũng phát ra ánh sáng xanh lục, vì có người đã nối gene của một protein phát sáng vào công tắc ấy. Bạn muốn biết công tắc đã bật đến mức nào.

Thế là bạn rót một ít dịch nuôi vào một máy đo. Máy cộng hết ánh sáng xanh rồi chia cho số tế bào: 505 đơn vị cho mỗi tế bào. Trông như một công tắc bật nửa chừng.

Rồi bạn nhỏ một giọt lên kính hiển vi. Có những tế bào sáng rực. Những tế bào khác thì tối. Bạn tìm một tế bào sáng nửa chừng, và không thấy.

Con số 505 là đúng, và nó không thuộc về tế bào nào trong bình. Mọi phương pháp của tập này mà bắt đầu bằng việc phá vỡ tế bào đều cho một con số như thế, vì ống nghiệm chứa món canh của cả triệu tế bào. **Bạn mất điều gì khi đo mọi tế bào cùng một lúc, và làm sao đo chúng từng tế bào một?**

Trước hết bạn thấy một trung bình có thể che giấu điều gì. Rồi bạn đi theo các tế bào qua một cái lỗ và qua một chùm sáng, mười nghìn tế bào trong một giây, và mỗi tế bào để lại một chấm. Phần khó không phải là cái máy: có người vẽ một đường quanh một số chấm, và câu trả lời của cả bài báo treo trên đường ấy. Bạn sẽ học cách hỏi đường ấy từ đâu ra.

## Mục tiêu

Sau chương này bạn có thể:

- tính trung bình của một mẻ cấy là hỗn hợp của hai loại tế bào;
- giải thích các tế bào đi hàng một qua đầu dò ra sao, và mỗi xung ánh sáng nói điều gì;
- nói vì sao ánh sáng trước chỉ là một gợi ý về kích thước của tế bào chứ không phải là phép đo kích thước;
- theo các con số đếm qua một dãy cổng, và tính xem một cổng khác làm câu trả lời đổi ra sao;
- đặt một vạch nhờ một đối chứng;
- sửa hai màu lẫn vào nhau, bằng số nguyên;
- quyết định một câu hỏi cần đếm tế bào hay cần nhìn chúng.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f7-15-ready
1. Một quả bóng rộng gấp đôi quả kia. Thể tích của hai quả so với nhau thế nào? (Tập F1, Thang kích thước.)
2. Một ngọn đèn chiếu vào một protein phát sáng. Ánh sáng quay trở lại đỏ hơn hay xanh lam hơn ánh sáng của đèn? (Chương 8, Ánh sáng.)
3. Người ta đo mười chiếc lá của một cây. Đó là mấy cây, và vì sao điều ấy quan trọng? (Tập F4, Đơn vị.)
4. Một đối chứng không có gì để tìm thấy cho bạn biết điều gì? (Chương 2, Đối chứng.)
5. Trong một mẫu $n$ tế bào, tỉ lệ tế bào xanh là $p$. Độ bất định của tỉ lệ này đổi thế nào khi bạn đếm số tế bào gấp bốn? (Tập F4, Bạn chắc đến đâu.)
:::

## Bản đồ của chương

@fig:f7-15-chapter-map cho thấy lối đi. Mục 1 và 2 đi từ cái bình đến *từng tế bào*. Mục 3 và 4 *quyết định* cái gì được tính. Mục 5 *phán xét* xem đếm có phải là việc nên làm hay không.

::: figure fig:f7-15-chapter-map {fig=f7-15-chapter-map width=1 alt="Một bản đồ có năm ô đánh số xếp thành ba hàng. Nhìn từng tế bào: 1 một trung bình, có hai đỉnh và một vạch đứt ở giữa, 2 hàng một, có các tế bào trong một dòng chảy. Quyết định: 3 một cổng, một đường quanh một số chấm, 4 hai màu, hai đường cong chồng lên nhau. Phán xét: 5 đếm hay nhìn, có một tế bào xanh đều và một tế bào có đốm."}
Lối đi qua chương. Các số là các mục. Các mũi tên cho biết bạn cần gì trước khi đi tiếp.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy.

1. Ánh sáng trung bình của một mẻ cấy tăng từ 109 lên 406. Có phải mỗi tế bào đều đã sáng hơn không?
2. Một biểu đồ có 10 000 tế bào. Hai sinh viên vẽ vạch cho chữ "xanh" bằng mắt, ai cũng cẩn thận. Người này có thể ra một tỉ lệ gấp đôi người kia không?
3. Một tế bào mang một thuốc nhuộm lục và không có thuốc nào khác. Đầu dò ánh sáng vàng có cho số đọc 0 không?

@sec:a-mean-that-no-cell-has trả lời câu thứ nhất, @sec:a-gate-is-a-decision câu thứ hai, và @sec:colours-that-spill-over câu thứ ba.
