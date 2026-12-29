---
title: Bốn chữ cái và chỗ chứa của chúng
source: content/G2-molecular-biology/02-the-double-helix/07-four-letters-and-their-room.md
source_hash: "00984f2e"
translator: agent:g2-ch02
reviewed_by: ""
---

Hai trăm megabyte, gồm ba mươi lăm tệp, nằm trong một phòng thí nghiệm gần Seattle vào năm 2018. Chúng không ở trên một ổ đĩa mà ở dưới đáy một cái ống nhỏ, dưới dạng DNA: hơn mười ba triệu mẩu ngắn, với các chữ cái theo thứ tự do một máy tính chọn. Một cái máy đọc lại các chữ cái, và mọi tệp trở về không sai một lỗi nào [@organick2018]. Vậy DNA chứa được một văn bản của chính chúng ta. Nó chứa được nhiều nhất bao nhiêu?

## Đếm các trình tự

Hãy bắt đầu từ cái nhỏ. Một base có thể là A, C, G hoặc T: bốn trình tự dài một base. Với độ dài hai, sau mỗi chữ trong bốn chữ có thể là mỗi chữ trong bốn chữ. Như thế là mười sáu, và phần (a) của @fig:g2-02-rooms cho thấy tất cả. Cứ thêm một base thì con số lại nhân với bốn.

::: figure fig:g2-02-rooms {fig=g2-02-rooms width=1 alt="Phần a: một hình vuông bốn hàng bốn cột với mười sáu trình tự hai base, từ AA đến TT. Phần b: số trình tự, trên một thang có các bước bằng nhau cho những lần nhân bằng nhau, theo độ dài từ 0 đến 20 base. Các chấm nằm trên một đường thẳng từ 1 đến khoảng một triệu triệu. Một đường gạch đánh dấu độ dài của hệ gene người. Chấm ở 16 là chấm đầu tiên nằm trên đường ấy."}
(a) Mọi trình tự hai base. (b) Có bao nhiêu trình tự với mỗi độ dài. Đường gạch là số cặp trong một hệ gene người, $3.055 \times 10^9$ [@nurk2022]. Từ độ dài 16 trở đi, số trình tự nhiều hơn số vị trí trong hệ gene.
:::

Để so sánh DNA với một ổ đĩa, ta cần một thước đo chung. *Bit* là lượng thông tin mà một câu trả lời cho câu hỏi có hay không mang lại. Một bit phân biệt hai thông điệp, hai bit phân biệt bốn, và $k$ bit phân biệt $2^k$. Tám bit là một byte.

::: proposition prop:g2-02-two-bits (Chỗ cho hai bit trong một base)
Giả sử một mạch được dựng từ bốn loại base và mọi thứ tự đều được phép. Khi ấy có $4^n$ trình tự khác nhau gồm $n$ base, và một trình tự như thế chứa được nhiều nhất $2n$ bit.
:::

::: proof
*Phép đếm.* Ta đi lên theo độ dài. Với $n = 1$ có 4 trình tự. Giả sử có $4^n$ trình tự dài $n$. Mỗi trình tự dài $n + 1$ là một trong số ấy với một trong bốn base thêm vào cuối, và hai trình tự như thế chỉ giống nhau khi cả hai phần đều giống nhau. Vậy có $4^n \times 4 = 4^{n+1}$ trình tự. Điều này đúng cho mỗi bước, nên đúng cho mọi độ dài.

*Các bit.* Để chứa $k$ bit, các trình tự phải ứng với $2^k$ thông điệp khác nhau. Hai thông điệp không được có cùng một trình tự, nếu không thì chẳng ai phân biệt được chúng. Vậy phải có ít nhất số trình tự bằng số thông điệp:
$$ 2^k \le 4^n = 2^{2n}. $$
Do đó $k \le 2n$. Giới hạn này đạt được: cho A, C, G và T ứng với 00, 01, 10 và 11, và mỗi base chứa đúng hai bit.
:::

Chứng minh này nói về phép đếm, và một chương trình máy tính có thể kiểm tra nó đến bước cuối cùng. Chương trình không kiểm tra được hai giả thiết trong câu đầu, vì chúng thuộc về hoá học. Có đúng bốn loại base không? Một số base mang thêm một nhóm nhỏ, và tế bào dùng điều ấy. Có phải mọi thứ tự đều được phép? Ta đã thấy một lí do để nghĩ như vậy: mọi cặp có cùng hình dạng.

## Mạch thứ hai để làm gì

Một mẩu chuỗi xoắn kép với $n$ cặp có $2n$ base. Nó có chứa được $4n$ bit không?

Không. Khi mạch thứ nhất đã viết xong thì mạch thứ hai cũng đã định. Nó không thêm thông điệp mới nào. Nhưng mạch thứ hai là một bản sao đầy đủ của thông điệp, bằng những chữ cái khác. Nếu một base trên mạch này bị hỏng, bạn ghép của nó vẫn nói được trước kia nó là gì, và tế bào có thể sửa lại. Điều ấy suy ra từ các cặp.

::: example ex:g2-02-human-genome-bytes (Bao nhiêu byte vừa trong một hệ gene người?)
Một bộ nhiễm sắc thể người có X chứa $3.055 \times 10^9$ cặp [@nurk2022].

*Bit.* Với hai bit cho mỗi cặp, $3.055 \times 10^9 \times 2 = 6.11 \times 10^9$ bit.

*Byte.* Chia cho tám, $6.11 \times 10^9/8 = 7.64 \times 10^8$ byte. Đó là 764 megabyte, nhiều hơn sức chứa của một đĩa CD cũ một chút.

*Con số này có nghĩa gì.* Nó là cỡ của trang giấy trắng, một giới hạn trên cho điều mà DNA này nói được. Những đoạn dài của hệ gene lặp đi lặp lại cùng những từ, và với một phần lớn của nó chưa ai biết công dụng.
:::

Các tệp năm 2018 không chạm tới giới hạn. Người viết lưu 1,10 bit trong mỗi base, hoặc 0,81 nếu tính cả những nhãn ngắn ở hai đầu mỗi mẩu, cần để tìm lại nó [@organick2018]. Một phần chỗ chứa được dùng để lặp lại thông điệp theo một cách khéo léo, để có thể sửa lỗi.

## Một địa chỉ dài bao nhiêu?

Giờ bạn trả lời được câu hỏi cuối trong các tiên đoán của mình. Một protein, hoặc một mạch ngắn làm trong phòng thí nghiệm, tìm một chỗ trong hệ gene người. Trình tự phải dài bao nhiêu để nó chỉ đứng ở đó một lần?

Nếu các chữ cái xếp theo thứ tự ngẫu nhiên, thì mỗi trình tự trong $4^n$ trình tự được kì vọng xuất hiện nhiều như nhau. Một mạch của hệ gene có khoảng $3.1 \times 10^9$ vị trí. Với $n = 10$ có $4^{10} = 1048576$ trình tự, nên mỗi trình tự được kì vọng khoảng 3 000 lần. Với $n = 16$ có $4^{16} = 4294967296$, nhiều hơn số vị trí, và một trình tự cho trước được kì vọng ít hơn một lần.

::: check chk:g2-02-six-letters
Bạn kì vọng trình tự GAATTC xuất hiện bao nhiêu lần trong hệ gene của *Escherichia coli* với 4 639 221 cặp, nếu các chữ cái xếp theo thứ tự ngẫu nhiên và cả bốn chữ đều thường gặp như nhau?
:::

Vậy một địa chỉ 16 chữ cái là gần mức ít nhất, hoặc 17 nếu tìm trên cả hai mạch. Một hệ gene thật không ngẫu nhiên, và có những từ đứng trong đó một triệu lần. Vì thế người ta đối chiếu một mạch ngắn với toàn bộ trình tự.

::: check chk:g2-02-room-for-a-name
Bạn muốn cho mỗi người trong 8 000 triệu người trên Trái Đất một cái tên DNA riêng, mọi tên dài bằng nhau. Mỗi tên cần ít nhất bao nhiêu base?
:::
