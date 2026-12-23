---
title: Thang pH
source: content/F2-chemistry-for-biology/14-acids-and-bases/04-the-ph-scale.md
source_hash: 2f644f75
translator: agent:f2-ch14
reviewed_by: ""
---

Nồng độ ion hydrogen của một tế bào sống vào khoảng $0.00000004$ mol trên lít. Trong dạ dày người nó vào khoảng $0.01$. Các con số này khó viết, khó đọc, và khó so sánh. Chúng cũng trải một khoảng rộng lớn: từ dung dịch này sang dung dịch khác, nồng độ ion hydrogen trải hơn một triệu triệu lần. Soren Sorensen gặp vấn đề này ở xưởng bia Carlsberg năm 1909 và giải quyết nó bằng một ý tưởng duy nhất. Đừng báo cáo nồng độ. Hãy báo cáo logarithm của nó, với một dấu trừ đằng trước để làm các giá trị thường gặp thành dương. Ông gọi kết quả là pH [@sorensen1909]. Đó là thước đo ta vẫn còn dùng.

## Một logarithm biến một khoảng khổng lồ thành một cái thang ngắn

pH là logarithm âm, cơ số mười, của nồng độ ion hydrogen tính bằng mol trên lít:
$$ \mathrm{pH} = -\log_{10}[\mathrm{H^+}]. $$
Logarithm trả lời một câu hỏi: mười luỹ thừa mấy cho ra con số này? Một nồng độ ion hydrogen bằng $10^{-2}$ cho một pH là 2. Một nồng độ $10^{-7}$ cho một pH là 7. Chuỗi số không vụng về trở thành một số nguyên nhỏ. @fig:f2-14-ph-scale đặt các dung dịch thường gặp lên thang đo.

::: figure fig:f2-14-ph-scale {fig=f2-14-ph-scale width=1.0 alt="Một thang pH nằm ngang chạy từ 0 bên trái đến 14 bên phải, với mỗi số nguyên được đánh dấu. Đầu trái ghi nhãn acid và đầu phải base, với trung hoà đánh dấu ở 7 chính giữa. Các dung dịch thường gặp nằm ở pH của chúng: acid dạ dày gần 2, nước chanh gần 2, giấm gần 3, cà phê đen gần 5, nước tinh khiết ở 7, máu ở 7.4, dung dịch baking soda gần 9, và ammonia gia dụng gần 11. Dưới thang đo một chú thích viết mỗi bước một đơn vị pH là một thay đổi mười lần ở ion hydrogen."}
Thang pH. pH thấp là acid, pH cao là base, và nước tinh khiết nằm ở 7, điểm trung hoà tìm thấy trong @sec:water-splits-itself. Mỗi bước một đơn vị là một thay đổi mười lần ở nồng độ ion hydrogen.
:::

::: definition def:f2-14-ph (pH) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**pH** của một dung dịch là logarithm âm cơ số mười của nồng độ ion hydrogen của nó tính bằng mol trên lít, $\mathrm{pH} = -\log_{10}[\mathrm{H^+}]$. Một pH thấp nghĩa là nhiều ion hydrogen và một dung dịch acid. Một pH cao nghĩa là ít ion hydrogen và một dung dịch base. Nước tinh khiết ở 25 độ Celsius có pH là 7, điểm trung hoà.
:::

## Mỗi bước là một thừa số mười

Dấu trừ và logarithm cùng nhau giấu một cái bẫy cho mắt. Các con số pH bước từng một, nhưng các ion hydrogen đằng sau chúng bước từng mười. Một dung dịch ở pH 4 có số ion hydrogen gấp mười lần một dung dịch ở pH 5. Một dung dịch ở pH 3 có số ion hydrogen gấp một trăm lần một dung dịch ở pH 5, vì hai bước nghĩa là mười nhân mười. Đây là lời đáp cho câu hỏi nêu ra ở phần mở đầu chương. Một bước pH không phải là một thay đổi nhỏ. Nó là một thay đổi mười lần ở acid.

::: example ex:f2-14-ph-step (Acid dạ dày mạnh hơn cà phê bao nhiêu lần?)
Acid dạ dày nằm gần pH 2. Cà phê đen nằm gần pH 5. Acid dạ dày chứa nhiều ion hydrogen gấp bao nhiêu lần?

Khoảng cách là $5 - 2 = 3$ đơn vị pH. Mỗi đơn vị là một thừa số mười, nên ba đơn vị là $10 \times 10 \times 10 = 1000$. Acid dạ dày chứa nhiều ion hydrogen gấp khoảng một nghìn lần cà phê đen, dù trên thang đo chúng trông chỉ cách nhau ba vạch.
:::

## Bên base có thước đo riêng

Tích số ion của @sec:water-splits-itself buộc các ion hydroxide với các ion hydrogen, nên bên base không cần một thang riêng, nhưng nó có một thang tiện dụng. pOH là logarithm âm của nồng độ ion hydroxide, $\mathrm{pOH} = -\log_{10}[\mathrm{OH^-}]$. Lấy logarithm của $K_\mathrm{w} = [\mathrm{H^+}][\mathrm{OH^-}] = 10^{-14}$ và hai thước đo cộng lại thành một hằng số:
$$ \mathrm{pH} + \mathrm{pOH} = 14 \quad \text{ở } 25\,\unit{°C}. $$
Vậy một dung dịch base ở pOH 2 thì ở pH 12. Bạn hiếm khi cần pOH, nhưng nó cho thấy thang acid và thang base là hai số đọc của một thế cân bằng, không phải hai thứ riêng biệt.

::: check chk:f2-14-ph-from-conc
Một dung dịch có $[\mathrm{H^+}] = 1.0 \times 10^{-3}\,\unit{mol/L}$. pH của nó là bao nhiêu? Nó acid hay base?
:::

::: check chk:f2-14-ph-gap
Một dung dịch ở pH 6 và một dung dịch khác ở pH 9. Dung dịch nào chứa nhiều ion hydrogen hơn, và gấp bao nhiêu lần?
:::

::: check chk:f2-14-poh
Một dung dịch tẩy rửa có pH là 12. pOH của nó là bao nhiêu, và nồng độ ion hydroxide của nó là bao nhiêu?
:::
