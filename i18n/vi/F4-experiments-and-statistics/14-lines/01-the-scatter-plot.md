---
title: Biểu đồ phân tán
source: content/F4-experiments-and-statistics/14-lines/01-the-scatter-plot.md
source_hash: 95839591
translator: agent:f4-ch14
reviewed_by: ""
---

Chương 6 bảo bạn vẽ một phép đo trước khi kiểm định nó, để hình dạng của dữ liệu có thể lên tiếng. Với hai phép đo cho mỗi cá thể, quy tắc đó vẫn đúng, và đồ thị cho thấy hai phép đo cùng lúc là thứ đầu tiên cần vẽ. Đặt phép đo thứ nhất dọc theo đáy và phép đo thứ hai theo cạnh bên. Mỗi cá thể thành một điểm, đặt ở cặp giá trị của nó. Đám điểm là bức tranh về cách hai phép đo đi cùng nhau.

::: definition def:f4-14-scatter-plot (Biểu đồ phân tán)
Một **biểu đồ phân tán** vẽ hai phép đo của mỗi cá thể thành một điểm, phép đo thứ nhất, $x$, dọc theo trục ngang và phép đo thứ hai, $y$, theo trục dọc. Một điểm đại diện cho một cá thể. Hình thế của đám điểm cho thấy hai phép đo đi cùng nhau thế nào: chúng cùng tăng, đi ngược nhau, hay không cho thấy mối liên hệ nào.
:::

Hãy đọc một biểu đồ phân tán theo ba đặc điểm, lần lượt. Thứ nhất là hướng. Khi đám điểm đi lên từ góc dưới bên trái đến góc trên bên phải, hai phép đo cùng tăng, và mối liên hệ là dương. Khi nó đi xuống từ góc trên bên trái đến góc dưới bên phải, phép đo này tăng thì phép đo kia giảm, và mối liên hệ là âm. Khi đám điểm không nghiêng, hai phép đo không cho thấy mối liên hệ thẳng nào. Đặc điểm thứ hai là dạng: các điểm theo một đường thẳng, một đường cong, hay không theo lối nào rõ? Chương này nói về trường hợp đường thẳng, nên phần còn lại dựa vào việc đám điểm trông như một đường nghiêng chứ không phải một chỗ uốn. Đặc điểm thứ ba là độ mạnh: các điểm nằm thành một hàng gọn, hay rải thành một đám lỏng quanh xu hướng? Một hàng gọn nói rằng phép đo thứ nhất ghim được phép đo thứ hai; một đám lỏng nói rằng nó chỉ tựa vào đó.

Đây là ví dụ xuyên suốt của chương. Vào năm buổi tối bạn ghi nhiệt độ không khí và đếm số tiếng gáy mà một con dế cây, *Oecanthus fultoni*, phát ra trong 15 giây. Ở đây mỗi buổi tối là một cá thể, hai phép đo của nó là một cặp, và năm cặp nằm bên dưới. Các con số được đặt ra để các tổng ra số nguyên. Chúng tăng với tốc độ gần với tốc độ mà Amos Dolbear đã báo cáo cho một loài dế cây năm 1897, tức khoảng 1.8 tiếng gáy trong 15 giây cho mỗi độ [@dolbear1897].

::: example ex:f4-14-the-data (Dữ liệu dế)
Năm buổi tối cho các cặp sau gồm nhiệt độ không khí tính bằng độ C và số tiếng gáy trong 15 giây: (14, 26), (16, 31), (18, 33), (20, 37) và (22, 43). Số đầu của mỗi cặp nằm dọc theo đáy và số thứ hai theo cạnh bên, nên buổi tối mát nhất nằm thấp bên trái ở 14 độ và 26 tiếng gáy, và buổi tối ấm nhất nằm cao bên phải ở 22 độ và 43 tiếng gáy. Khi vẽ ra, năm điểm đi lên từ góc dưới bên trái đến góc trên bên phải thành một hàng gần thẳng. Hướng là dương, dạng là một đường thẳng, và độ mạnh trông cao, vì các điểm nằm sát một lối đi lên duy nhất.
:::

@fig:f4-14-scatter vẽ năm điểm trên các trục có nhãn. Đám điểm đi lên về bên phải, và nó chặt: bạn có thể đặt một cây thước qua các điểm và chỉ trượt mỗi điểm một chút. Cách đọc đó, hướng dương và độ mạnh cao, là thứ hai mục tiếp theo biến thành con số. Đồ thị đến trước vì cùng lí do như ở Chương 6: một con số đại diện cho một mối liên hệ thẳng chỉ an toàn để tính khi mắt bạn đã kiểm rằng đám điểm đúng là một đường nghiêng, không phải một đường cong hay một điểm lẻ kéo lệch phần còn lại.

::: figure fig:f4-14-scatter {fig=f4-14-scatter width=0.9 alt="Một biểu đồ phân tán trên các trục có nhãn. Trục ngang là nhiệt độ không khí tính bằng độ C từ mười đến hai mươi bốn, trục dọc là số tiếng gáy trong mười lăm giây từ hai mươi đến bốn mươi lăm. Năm điểm đi lên đều từ góc dưới bên trái, ở mười bốn độ và hai mươi sáu tiếng gáy, đến góc trên bên phải, ở hai mươi hai độ và bốn mươi ba tiếng gáy. Các điểm nằm sát một lối thẳng đi lên, một đám chặt. Chưa có đường thẳng nào vẽ qua chúng."}
Năm buổi tối, mỗi buổi một điểm. Đọc hướng trước, rồi dạng, rồi độ mạnh. Chưa có đường thẳng nào được vẽ, vì mắt nên phán xét đám điểm trước khi có con số nào làm việc đó.
:::

::: check chk:f4-14-read-direction
Với mỗi cặp phép đo, hãy nói bạn mong biểu đồ phân tán đi lên, đi xuống, hay không nghiêng rõ: chiều cao của một cây và khối lượng của nó; nhiệt độ không khí và thời gian một người bật lò sưởi; ngày trong tuần và chiều dài của một con cá.
:::

Một biểu đồ phân tán cũng cảnh báo bạn trước khi một con số làm được. Một điểm lẻ nằm xa phần còn lại có thể kéo một tóm tắt đường thẳng về phía nó, và đồ thị cho thấy nó ở chỗ mà một con số đơn độc sẽ giấu đi. Một đám điểm uốn cong, lên rồi xuống, thì không phải là mối liên hệ thẳng, dù bạn đo cách nào, và chỉ đồ thị nói cho bạn điều đó. Vậy biểu đồ phân tán không phải là một bước làm trước công việc thật. Nó là phép kiểm quyết định các công cụ đường thẳng của chương này có hợp với dữ liệu hay không.
