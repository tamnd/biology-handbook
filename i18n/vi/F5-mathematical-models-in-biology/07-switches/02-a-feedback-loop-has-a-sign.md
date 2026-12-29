---
title: Vòng điều hoà ngược có dấu
source: content/F5-mathematical-models-in-biology/07-switches/02-a-feedback-loop-has-a-sign.md
source_hash: "f5b6c861"
translator: agent:f5-ch07
reviewed_by: ""
---

Buổi hoà nhạc kết thúc và một người vỗ tay. Những người khác nghe thấy và vỗ theo, và tiếng vỗ ấy kéo thêm nhiều người nữa. Một căn phòng nóng quá, và bạn mở cửa sổ. Căn phòng mát đi. Trong cả hai câu chuyện, một thay đổi quay về chỗ bắt đầu của nó qua một thứ khác. Trong khán phòng, nó quay về như một cú đẩy tiếp tới. Trong căn phòng, nó quay về như một cú đẩy chống lại thay đổi.

::: definition def:f5-07-feedback-loop (Vòng điều hoà ngược) {lean="none: a definition in words; no formal statement is made"}
**Vòng điều hoà ngược** là một chuỗi ảnh hưởng khép kín: một thay đổi ở thứ nhất làm thứ hai thay đổi, và cứ thế, cho tới khi thứ cuối cùng làm thứ nhất thay đổi. Vòng là dương tính khi nó cộng thêm vào thay đổi ban đầu, và âm tính khi nó chống lại thay đổi ấy.
:::

Hai từ này là dấu, như trong số học. Chúng không nói gì về tốt hay xấu.

## Ô và mũi tên cho đường sữa

Hãy đi theo từng bộ phận của vi khuẩn. Bốn sự kiện là đủ.

1. Gene của permease và gene của enzyme nằm cạnh nhau và được đọc cùng nhau. Thứ gì làm tăng cái này thì cũng làm tăng cái kia.
2. Một protein gọi là protein ức chế bám trên DNA ở phía trước các gene này và chặn việc đọc.
3. Chất cảm ứng, ở đây là TMG, gắn vào protein ức chế. Khi đó protein ức chế rời DNA.
4. Permease đưa chất cảm ứng vào tế bào. Khi permease ở mức đầy đủ, theo Novick và Weiner, TMG bên trong nhiều gấp khoảng 100 lần bên ngoài [@novick1957].

Bây giờ hãy vẽ mỗi ảnh hưởng thành một mũi tên đứt nét có dấu. Dấu cộng nói: nhiều thứ này hơn thì nhiều thứ kia hơn. Dấu trừ nói: nhiều thứ này hơn thì ít thứ kia hơn. Nhiều permease hơn, nhiều chất cảm ứng bên trong hơn: cộng. Nhiều chất cảm ứng hơn, ít protein ức chế hoạt động hơn: trừ. Nhiều protein ức chế hơn, tạo ra ít hơn: trừ. Tạo ra nhiều hơn, nhiều permease hơn: cộng. Phần (a) của @fig:f5-07-two-loops vẽ vòng này.

::: figure fig:f5-07-two-loops {fig=f5-07-two-loops width=1 alt="Hai vòng gồm các ô bo tròn nối bằng mũi tên đứt nét có dấu. Vòng a: từ permease đến chất cảm ứng bên trong, dấu cộng; từ chất cảm ứng bên trong đến protein ức chế hoạt động, dấu trừ; từ protein ức chế hoạt động đến permease, dấu trừ. Vòng này ghi hai dấu trừ, dương tính. Vòng b: từ gene làm việc đến protein ức chế, dấu cộng; từ protein ức chế đến gene làm việc, dấu trừ. Vòng này ghi một dấu trừ, âm tính."}
Hai vòng, với các ảnh hưởng là mũi tên đứt nét. (a) Vòng của các gene đường sữa. Bước tạo ra được bỏ qua ở đây, nên protein ức chế tác động thẳng lên permease. (b) Một protein ức chế chặn gene của chính nó.
:::

Hãy đẩy nhẹ vòng này rồi đi một lượt quanh nó. Permease tăng một chút. Vậy chất cảm ứng tăng một chút. Vậy protein ức chế giảm một chút. Vậy permease tăng. Cú đẩy quay về với cùng dấu, nên vòng là dương tính. Trên đường đi có hai dấu trừ, và dấu thứ hai đảo lại dấu thứ nhất.

**Quy tắc dấu.** *Hãy đếm dấu trừ khi đi quanh vòng. Số chẵn, kể cả số không, cho vòng dương tính. Số lẻ cho vòng âm tính.* Đó là quy tắc nhân các số có dấu, và lí do cũng như vậy: mỗi dấu trừ đảo hướng một lần.

| Vòng | Số dấu trừ | Dấu |
| --- | --- | --- |
| một protein giúp tạo ra chính nó | 0 | dương tính |
| một protein ức chế chặn gene của chính nó | 1 | âm tính |
| hai protein ức chế, mỗi protein chặn gene của protein kia | 2 | dương tính |
| ba protein ức chế thành vòng, mỗi protein chặn protein kế tiếp | 3 | âm tính |

Vòng thứ ba sẽ trở lại ở @sec:a-switch-of-two-repressors. Vòng thứ tư có thể tạo ra nhịp, và Chương 8, Nhịp điệu, dựng nó lên.

## Vòng âm tính làm gì

Chương 3, Tốc độ thay đổi, có phương trình của một protein được tạo ra ở tốc độ không đổi $k$ và mất đi ở tốc độ $g$ cho mỗi bản sao: $dx/dt = k - g\,x$. Nó có một trạng thái dừng, ở $k/g$. Bây giờ hãy để lượng tạo ra phụ thuộc số bản sao $x$. Viết $f(x)$ cho lượng tạo ra, tính bằng bản sao mỗi giờ:
$$ \frac{dx}{dt} = f(x) - g\,x. $$ {#eq:f5-07-general}
Nói bằng lời: con số thay đổi theo *lượng tạo ra trong một giờ trừ đi lượng mất đi trong một giờ*.

Trong một vòng âm tính, nhiều bản sao hơn thì tạo ra ít hơn, nên $f$ giảm khi $x$ tăng. Lượng tạo ra là một đường đi xuống, lượng mất đi là một đường đi lên. Chúng chỉ có thể cắt nhau một lần.

::: remark rem:f5-07-one-zero (Một nghiệm)
*Từ môn giải tích.* Một hàm liên tục dương ở một chỗ và âm ở một chỗ khác thì có một nghiệm ở giữa. Nếu nó giảm suốt, nó chỉ có một nghiệm.
:::

::: proposition prop:f5-07-one-rest (Vòng âm tính có một trạng thái dừng) {lean="none: a short use of the intermediate value theorem, written out in the proof"}
Cho $f$ liên tục với $x \ge 0$, với $f(0) > 0$ và $f(x) \ge 0$, và $f$ không bao giờ tăng khi $x$ lớn lên. Cho $g$ lớn hơn không. Khi đó @eq:f5-07-general có đúng một trạng thái dừng với $x \ge 0$, và trạng thái ấy ổn định.
:::

::: proof
Đặt $h(x) = f(x) - g\,x$. Phần thứ nhất không bao giờ tăng, còn phần thứ hai, $-g\,x$, thì giảm. Vậy $h$ giảm suốt.

*Có một nghiệm.* Tại $x = 0$ ta có $h(0) = f(0) > 0$. Lấy một $x$ bất kì lớn hơn $f(0)/g$. Khi đó $g\,x > f(0) \ge f(x)$, nên $h(x) < 0$. Một hàm liên tục đi từ dương xuống âm thì bằng không ở một chỗ nằm giữa.

*Chỉ có một nghiệm, và nó ổn định.* Vì $h$ giảm suốt, nó dương ở trước chỗ ấy và âm ở sau. Vậy số bản sao tăng khi ở dưới trạng thái dừng và giảm khi ở trên. Từ cả hai phía nó đều đi về trạng thái dừng.
:::

Vậy một tế bào có vòng như thế có một mức cho mỗi cường độ tín hiệu, dù trước đó đã xảy ra chuyện gì. Nếu bạn lấy tín hiệu đi rồi chờ, quá khứ mất dấu. Vòng âm tính giữ một mức. Tập A2 cho thấy cơ thể dùng những vòng như thế ra sao, dưới tên [[negative-feedback>|điều hoà ngược âm tính]]. Chứng minh trên nói về một ô có vòng tác động ngay. Một vòng có đường đi dài hoặc có độ trễ có thể làm được nhiều hơn, như Chương 8 cho thấy.

Muốn có trí nhớ, ta cần hai trạng thái dừng ở cùng một tín hiệu. Vậy trong mô hình một ô, lượng tạo ra phải tăng theo số bản sao ở một đoạn nào đó. Vòng phải dương tính. Dấu chỉ nói rằng có thể có hai trạng thái. Chúng có thật sự ở đó hay không là chuyện của các con số.

::: check chk:f5-07-sign-of-heat
Bạn lạnh và run. Run sinh ra nhiệt, và nhiệt làm bạn ngừng run. Hãy viết chuỗi này cùng các dấu. Đây là loại vòng nào?
:::

::: check chk:f5-07-one-way
Gene của enzyme beta-galactosidase được đọc cùng với gene của permease. Enzyme không cắt TMG. Khi tín hiệu là TMG, enzyme có thuộc về vòng không? Hãy dùng các mũi tên.
:::
