---
title: Một màu che một màu
source: content/G1-genetics/06-genes-that-act-together/03-a-colour-that-hides-a-colour.md
source_hash: aed72948
translator: agent:g1-c1-06
reviewed_by: ""
---

Chó Labrador có ba màu lông: đen, nâu sô-cô-la và vàng. Hai gene đặt màu, và chúng hoạt động trong một con đường ngắn, nên đây là một trường hợp át chế rõ ràng. Gene thứ nhất, gọi là $B$, quyết định sắc độ của sắc tố sẫm: chó $B\_$ tạo sắc tố đen và chó $bb$ tạo sắc tố nâu. Gene thứ hai, gọi là $E$, quyết định sắc tố sẫm ấy có được đặt vào lông hay không. Một con chó có ít nhất một $E$ thì đặt sắc tố sẫm vào lông; một con chó $ee$ không thể, nên lông nó chỉ hiện sắc tố vàng nhạt bên dưới, bất kể gene $B$ sẽ tạo ra gì [@griffiths2020].

Hãy đọc điều đó như một con đường, như ở bên trái @fig:g1-06-recessive-epistasis. Gene $E$ chạy một bước sớm: nó bật con đường sắc tố sẫm lên. Gene $B$ chạy một bước sau: nó đặt sắc độ của sắc tố sẫm thành đen hay nâu. Nếu công tắc sớm tắt, vì con chó là $ee$, thì bước sau không bao giờ chạy, và sắc độ do gene $B$ đặt không thể lộ ra. Con chó vàng dù nó là $BB$, $Bb$ hay $bb$. Vậy $ee$ che gene $B$. Kiểu gene lặn của một gene che gene kia, và điều đó có một cái tên.

::: definition def:recessive-epistasis (Át chế lặn)
**Át chế lặn** là át chế trong đó kiểu gene lặn của một gene, hiện diện dưới dạng hai allele lặn, che tác dụng của một gene thứ hai. Gene che phải đồng hợp lặn thì mới che được gene kia; một allele trội là đủ để gene thứ hai lộ ra. Ở chó Labrador, $ee$ át chế gene $B$: một con chó $ee$ thì vàng bất kể các allele $B$ của nó. Một phép lai giữa hai thể dị hợp kép cho tỉ lệ chín trên ba trên bốn.
:::

Hãy làm phép lai trong @fig:g1-06-recessive-epistasis. Cả hai cây bố mẹ đều là $BbEe$, những con chó đen mỗi con mang một allele nâu ẩn và một allele vàng ẩn. Mười sáu ô sắp thành các nhóm thông thường. Chín con chó $B\_E\_$ tạo sắc tố sẫm và đặt nó vào lông, và nó đen: chín đen. Ba con chó $bbE\_$ đặt sắc tố sẫm vào lông, nhưng nó nâu: ba sô-cô-la. Còn lại ba con $B\_ee$ và một con $bbee$. Cả bốn con này đều $ee$, nên không con nào đặt được sắc tố sẫm nào vào lông, và cả bốn con đều vàng. Ba cộng một là bốn. Bốn nhóm của phép lai hai tính gộp thành ba lớp: chín đen trên ba sô-cô-la trên bốn vàng.

::: figure fig:g1-06-recessive-epistasis {fig=g1-06-recessive-epistasis width=1 alt="Bên trái, một con đường hai bước: gene E bật bước sắc tố sẫm lên, rồi gene B đặt sắc độ thành đen hay nâu; một ghi chú nói nếu e e, công tắc tắt và lông vàng. Bên phải, một hình vuông Punnett bốn nhân bốn cho B b E e lai với B b E e, mười sáu ô gắn nhãn kiểu gene của chúng. Chín ô có B và E được tô đen và ghi đen; ba ô là b b với E được tô nâu và ghi sô-cô-la; bốn ô là e e được tô vàng nhạt và ghi vàng. Dưới cùng, các phép đếm ghi chín đen trên ba sô-cô-la trên bốn vàng."}
Trái: con đường màu lông. Gene $E$ bật sắc tố sẫm lên, và gene $B$ đặt sắc độ của nó. Phải: phép lai $BbEe \times BbEe$. Chín con chó $B\_E\_$ đen và ba con $bbE\_$ sô-cô-la, nhưng cả bốn con $ee$ đều vàng, vì công tắc tắt. Một con $bbee$ gia nhập ba con $B\_ee$ ở lớp vàng, nên chín trên ba trên ba trên một thành chín trên ba trên bốn.
:::

::: example ex:g1-06-labrador-count (Số đếm trông đợi cho chín trên ba trên bốn)
Giả sử một trại chó nuôi $N = 640$ chó con từ các phép lai $BbEe \times BbEe$. Lớp đen lấy $9/16$, lớp sô-cô-la $3/16$ và lớp vàng $4/16$. Vậy
$$ 640 \times \tfrac{9}{16} = 360 \quad\text{đen}, $$
$$ 640 \times \tfrac{3}{16} = 120 \quad\text{sô-cô-la}, $$
$$ 640 \times \tfrac{4}{16} = 160 \quad\text{vàng}. $$
Ba số cộng lại là $360 + 120 + 160 = 640$. Lớp vàng là nhóm một màu lớn nhất sau đen, vì nó gom hai nhóm của phép lai hai tính vào một.
:::

Dấu hiệu của át chế lặn là một lớp của phép lai hai tính nuốt một lớp khác. Lớp vàng, bốn phần mười sáu, là ba con $B\_ee$ cộng một con $bbee$: một nhóm ba nối với thể lặn kép lẻ loi. Mỗi khi một tỉ lệ đọc là chín trên ba trên bốn, hãy tìm một gene mà kiểu gene lặn của nó tắt một con đường đi, để thể lặn kép lẻ loi bị giấu trong một nhóm lớn hơn. Đó là cách đọc ngược, từ tỉ lệ về con đường, và @sec:one-gene-one-enzyme biến nó thành một bài luyện.

::: check chk:g1-06-why-yellow
Vì sao một con chó Labrador $bbee$ vàng chứ không nâu, dù nó mang hai allele $b$ cho sắc tố nâu? Gene nào đang che gene nào?
:::

::: check chk:g1-06-recessive-which-homo
Trong át chế lặn, gene che phải có bao nhiêu allele lặn thì mới che được gene kia? Một con chó $Bbee$ màu gì, và một con chó $BbEe$ màu gì?
:::

::: check chk:g1-06-nine-three-four-genotypes
Hãy tách tỉ lệ chín trên ba trên bốn trở lại thành các phần mười sáu. Những kiểu gene nào tạo nên lớp vàng bốn phần mười sáu?
:::
