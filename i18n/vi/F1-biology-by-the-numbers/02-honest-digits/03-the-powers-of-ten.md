---
title: Các luỹ thừa của mười
source: content/F1-biology-by-the-numbers/02-honest-digits/03-the-powers-of-ten.md
source_hash: e524ecfa
translator: agent:f1-ch02
reviewed_by: ""
---

Sinh học trải trên một dải kích thước mênh mông. Một protein vài nanômét; một tế bào vài micrômét; bạn chừng vài mét; lớp da sống của Trái Đất rộng hàng nghìn kilômét. Viết những con số như vậy thành những chuỗi số không là chuốc lấy sai lầm: 30000000000000 là ba mươi nghìn tỉ hay ba trăm nghìn tỉ? Bạn không thể biết qua một cái liếc, mà người chép lại cũng thế. Lối viết khoa học chữa điều này. Mọi con số được viết thành một hoặc hai chữ số trước một dấu phẩy, nhân một luỹ thừa của mười.

$$ \text{con số} = a \times 10^{n}, \qquad 1 \le a < 10. $$

Phần $a$ là hệ số; nó mang các chữ số bạn tin. Luỹ thừa $10^{n}$ mang độ lớn: $n$ là bậc độ lớn, số các số mười nhân với nhau. Vậy ba mươi nghìn tỉ là $3 \times 10^{13}$: số $3$ là một chữ số ta tin, và $10^{13}$ nói nó cao mười ba số mười trên một. Một protein ngang \qty{5}{nm} là $5 \times 10^{-9}$ mét; dấu trừ nói chín bước *xuống* từ một. Bạn đã gặp cái thang luỹ thừa này như [[order-of-magnitude]] ở Chương 1; lối viết khoa học là cách viết một con số sao cho bậc độ lớn của nó là thứ bạn thấy trước nhất. @fig:f1-02-powers-line đặt vài kích thước của sinh học lên cái thang.

::: figure fig:f1-02-powers-line {fig=f1-02-powers-line width=0.95 alt="Một cái thang đứng các luỹ thừa của mười từ mười mũ trừ chín mét ở đáy tới mười mũ chín ở đỉnh, mỗi bậc là một luỹ thừa của mười. Các dấu trên nó: một protein tại khoảng mười mũ trừ tám mét, một vi khuẩn gần mười mũ trừ sáu, một tế bào người gần mười mũ trừ năm, một con kiến gần mười mũ trừ ba, một người gần mười mũ không, một con cá voi giữa mười mũ một và mười mũ hai, và một khu rừng gần mười mũ ba. Các tiền tố nanô, micrô, mili, kilô, mega và giga được gọi tên bên cạnh luỹ thừa của chúng."}
Các kích thước của sinh học trên cái thang các luỹ thừa của mười. Mỗi bậc gấp mười lần bậc dưới nó. Chỗ của một vật trên cái thang là bậc độ lớn của nó; lối viết khoa học viết chỗ đó thành số mũ.
:::

Các luỹ thừa của mười cũng có tên, các tiền tố, đứng trước một đơn vị để nâng hay hạ nó trên cái thang. Sinh học dùng nhóm này nhiều nhất:

| Tiền tố | Kí hiệu | Hệ số |
| --- | --- | --- |
| nanô | n | $10^{-9}$ |
| micrô | $\mu$ | $10^{-6}$ |
| mili | m | $10^{-3}$ |
| kilô | k | $10^{3}$ |
| mega | M | $10^{6}$ |
| giga | G | $10^{9}$ |
| tera | T | $10^{12}$ |

Một tiền tố là một luỹ thừa của mười đội một cái tên. Một nanômét là $10^{-9}$ mét, một micrômét là $10^{-6}$ mét, một kilôgam là $10^{3}$ gam. Vậy bề ngang của một tế bào, \qty{10}{\micro m}, là $10 \times 10^{-6} = 10^{-5}$ mét, và bạn có thể chuyển giữa dạng tiền tố và dạng luỹ thừa tuỳ ý. Hãy chọn tiền tố làm hệ số thành một con số nhỏ, thân thiện: một vi khuẩn gọi là \qty{1}{\micro m} thì hay hơn \qty{0.000001}{m} hay \qty{1000}{nm}.

::: example ex:f1-02-write-in-powers (Từ số không tới luỹ thừa và ngược lại)
Ba mươi nghìn tỉ là một số 3 theo sau là mười ba số không:
$$ 30\,000\,000\,000\,000 = 3 \times 10^{13}. $$
Đếm các vị trí từ ngay sau số 3 tới hết: mười ba. Đi theo chiều kia, một ribosome ngang khoảng \qty{20}{nm} là
$$ 20 \times 10^{-9}\ \mathrm{m} = 2 \times 10^{-8}\ \mathrm{m}, $$
một chữ số trước dấu phẩy và độ lớn trong số mũ. Hệ số 2 giữ cái ta tự nhận là biết; $10^{-8}$ giữ nó nhỏ cỡ nào.
:::

Viết theo lối này, một con số đeo độ lớn ngay trên tay áo, và hai con số dễ so: bạn nhìn trước vào các số mũ, cho biết chúng cách nhau bao nhiêu bậc độ lớn, rồi mới tới các hệ số. Nó cũng làm câu hỏi kế tiếp sắc lại. Độ lớn nằm trong số mũ; sự tự nhận biết nằm trong hệ số. Vậy câu hỏi thật về sự trung thực là: hệ số đáng có bao nhiêu chữ số? @fig:f1-02-anatomy-of-a-number mổ xẻ một con số để cho thấy hai công việc, và @sec:how-many-digits-are-real trả lời câu hỏi.

::: figure fig:f1-02-anatomy-of-a-number {fig=f1-02-anatomy-of-a-number width=0.75 alt="Con số ba nhân mười mũ mười ba vẽ to và mổ xẻ bằng hai dấu ngoặc. Một ngoặc dưới số 3 ghi là hệ số: các chữ số ta tin. Một ngoặc dưới mười mũ mười ba ghi là luỹ thừa của mười: con số lớn chừng nào, bậc độ lớn của nó. Một mũi tên chỉ vào số mũ 13 và gọi tên nó là bậc độ lớn."}
Một con số trong lối viết khoa học làm hai việc với hai phần. Hệ số mang các chữ số tin được; luỹ thừa của mười mang độ lớn. Sự trung thực là một câu hỏi chỉ về hệ số.
:::

::: check chk:f1-02-to-powers
Hãy viết mỗi số sau theo lối viết khoa học, với một chữ số trước dấu phẩy: 37,2 nghìn tỉ tế bào của số đếm năm 2013; một màng tế bào dày \qty{4}{nm}; \qty{5}{L} máu trong một cơ thể, tính bằng mét khối.
:::

::: check chk:f1-02-which-prefix
Một vi khuẩn dài $2 \times 10^{-6}$ mét. Tiền tố nào làm độ dài của nó thành một số nguyên nhỏ, và độ dài với tiền tố đó là bao nhiêu?
:::
