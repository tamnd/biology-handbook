---
title: Tốc độ qua các thang đo
source: content/M1-proteins-and-enzymes/11-measuring-speed/08-speed-across-scales.md
source_hash: "2a05adeb"
translator: agent:m1-ch11
reviewed_by: ""
---

*Một tế bào.* Một enzyme trong tế bào sống no hay đói? Bryson Bennett và cộng sự đo nồng độ các phân tử nhỏ trong vi khuẩn đường ruột *Escherichia coli* và so sánh chúng với các giá trị $K_\mathrm{M}$ đã biết. Trong 83 phần trăm số cặp, cơ chất nhiều hơn $K_\mathrm{M}$, và trong 59 phần trăm thì nhiều hơn mười lần [@bennett2009]. Trong một đoạn của con đường sử dụng glucose, các cơ chất ở gần $K_\mathrm{M}$. Ở đó, một thay đổi của cơ chất làm tốc độ đổi ngay.

Hằng số xúc tác trong ống nghiệm có phải là tốc độ trong tế bào không? Dan Davidi và cộng sự so sánh hai thứ cho 132 phản ứng enzyme của cùng vi khuẩn ấy. Tính trung bình, các tốc độ cao nhất trong tế bào khớp với ống nghiệm trong vòng khoảng ba đến bốn lần, trên một dải rộng nhiều luỹ thừa của mười [@davidi2016].

*Một chiếc lá.* Rubisco của rau chân vịt có thể cố định ba phân tử carbon dioxide trong một giây. Trong tế bào, dưới không khí ngày nay, nó làm được khoảng 1,2, vì ở đó carbon dioxide hiếm và oxygen chen ngang. Một vi khuẩn lam có rubisco với hằng số xúc tác cao nhất từng biết, 14 mỗi giây. Nhưng $K_\mathrm{M}$ của nó là khoảng \qty{170}{µmol/L} carbon dioxide, còn của rau chân vịt là \qty{12}{µmol/L}. Trong cùng không khí ấy nó chỉ làm được 0,7 [@flamholz2019]. Vi khuẩn lam sống tốt với nó, vì vi khuẩn bơm carbon vào khoảng không gian quanh enzyme của mình. Vậy không một hằng số riêng lẻ nào cho bạn biết enzyme nào tốt hơn. Bạn còn cần biết cơ chất.

::: estimate est:m1-11-leaf-machine (Một gam rubisco cố định bao nhiêu carbon dioxide?)
Một trung tâm hoạt động của rubisco rau chân vịt đi cùng một chuỗi lớn khoảng \qty{53000}{g/mol} và một mạch nhỏ khoảng 14 000 [@uniprotrubisco]. Cộng lại là $53000 + 14000 = 67000$. Vậy một gam chứa $1/67000 = 1.5 \times 10^{-5}$ mol trung tâm hoạt động.

Với 1,2 vòng trong một giây, mỗi trung tâm làm $3600 \times 1.2 = 4320$ vòng trong một giờ có ánh sáng.

Đó là $1.5 \times 10^{-5} \times 4320 = 0.065$ mol carbon dioxide. Với \qty{44}{g/mol}, nó là $0.065 \times 44 = 2.9$ gam.

Ngay cả một enzyme chậm như thế cũng chuyển được hơn khối lượng của chính nó trong một giờ.
:::

*Một cơ thể.* Phần lớn các chất rời khỏi máu theo từng bước một nửa, lúc đầu nhanh, về sau chậm. Rượu thì giảm gần như theo một đường thẳng. Enzyme của gan nhận phần lớn rượu đạt nửa tốc độ ở khoảng một phần mười lượng mà vài li rượu đem lại. Vậy enzyme đã đầy, và một enzyme đầy làm việc ở bậc không. Giữa người với người, mức giảm trải từ 10 đến 35 miligam trong 100 mililít mỗi giờ [@jones2010]. Với độ phân tán như thế, không ai có thể dùng một công thức mà tính ra khi nào một người đủ sức lái xe.

*Một đồng cỏ.* Năm 1959 nhà sinh thái học C. S. Holling đếm xem một kẻ săn mồi bắt bao nhiêu con mồi khi con mồi ngày càng nhiều. Con số ấy đi ngang. Kẻ săn đang xử lí một con mồi thì không bắt con khác. Phương trình của ông có cùng dạng với phương trình của Michaelis và Menten [@holling1959]. Con mồi thay cho cơ chất, con vật đi săn thay cho enzyme. Thời gian xử lí một con mồi thay cho vòng của một enzyme đang bận, $1/k_\mathrm{cat}$. Bàn tay bạn ở @lab:m1-11-hand cũng đã là một kẻ đi săn.

Công thức đi được từ một phân tử tới một đồng cỏ vì lí do cũng đi cùng nó. Ở đâu đó có một số chỗ cố định, và mỗi chỗ bị chiếm trong một lúc.

::: check chk:m1-11-hungry-or-full
Một enzyme trong tế bào có $K_\mathrm{M}$ là \qty{0.1}{mmol/L}, và cơ chất của nó ở \qty{1}{mmol/L}. Cơ chất tăng gấp đôi. Tốc độ tăng bao nhiêu phần trăm? Còn nếu cơ chất ở \qty{0.01}{mmol/L}?
:::
