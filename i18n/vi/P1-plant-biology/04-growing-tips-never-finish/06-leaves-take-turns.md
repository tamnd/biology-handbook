---
title: Những chiếc lá xoay lượt
source: content/P1-plant-biology/04-growing-tips-never-finish/06-leaves-take-turns.md
source_hash: "c9949e2b"
translator: agent:p1-ch04
reviewed_by: ""
---

Hãy cầm một chồi thẳng đứng trước mặt và nhìn nó từ trên xuống, dọc theo thân. Ở cây lúa, mọi lá đứng thành hai hàng, bên trái và bên phải. Ở húng quế bạn thấy một hình chữ thập: các lá mọc thành cặp, và mỗi cặp nằm ngang so với cặp phía dưới. Trên một cành sồi hay cành xoài, thoạt nhìn mọi thứ lộn xộn. Hãy buộc một sợi chỉ vào cuống một chiếc lá, và dẫn nó đến chiếc lá kế tiếp ở cao hơn, rồi chiếc kế tiếp nữa. Sợi chỉ chạy quanh thân theo đường xoắn với các bước gần bằng nhau.

Trật tự của lá trên thân có một cái tên, [[phyllotaxis>|sự sắp xếp lá]], và Tập P5 dành một chương cho cách nó hình thành. Ở đây bạn học đọc nó. Tất cả những gì bạn cần là góc quay từ một chiếc lá đến chiếc kế tiếp, nhìn từ trên xuống, tính bằng phần của một vòng tròn. @fig:p1-04-leaf-orders cho thấy bốn trật tự.

::: figure fig:p1-04-leaf-orders {fig=p1-04-leaf-orders width=1 alt="Bốn sơ đồ của một chồi nhìn từ trên xuống, lá già nhất ở ngoài cùng. Hình a: nửa vòng, các lá 1 đến 6 thành hai hàng bên trái và bên phải, như ở lúa. Hình b: các cặp lá bắt chéo nhau, ba cặp, như ở húng quế. Hình c: hai phần năm vòng, các lá 1 đến 6, với lá 6 trên cùng đường với lá 1, như ở sồi. Hình d: ba phần tám vòng, các lá 1 đến 9, với lá 9 trên cùng đường với lá 1, như ở dương. Trong c và d, một đường xoắn mảnh có một chấm cho mỗi chiếc lá chạy ở giữa."}
Bốn trật tự của lá, nhìn từ trên xuống. Các số cho biết thứ tự lá mọc lên, và lá già nhất ở ngoài cùng. Trong (c) và (d), đường xoắn mảnh ở giữa đi từ lá này đến lá kia, mỗi lá một chấm. Đây là hình vẽ với các góc chính xác. Lá thật lệch đi vài độ.
:::

Nếu góc quay là một nửa vòng thì lá 3 đứng trên lá 1. Nếu nó là một phần ba, như ở nhiều cành dẻ gai và cành phỉ, thì lá 4 đứng trên lá 1. Sồi, táo và anh đào có góc gần hai phần năm, còn dương và lê gần ba phần tám [@okabe2015]. Ở đó lá nào đứng trên lá đầu tiên? Chứng minh một lần thì nhanh hơn là vẽ lại mỗi lần.

::: proposition prop:p1-04-rational-turn (Lá nào đứng trên lá nào)
Cho $p$ và $q$ là các số nguyên với $q > 0$, và cho phân số $p/q$ ở dạng tối giản. Nếu mỗi lá mới cách lá trước nó $p/q$ vòng, luôn quay theo cùng một chiều, thì lá $n + q$ đứng trên lá $n$, và không lá nào ở giữa hai lá ấy đứng trên lá $n$.
:::

::: proof
Từ lá $n$ đến lá $n + k$ có $k$ bước, và cộng lại chúng làm thành $k \times p/q$ vòng. Lá sau đứng trên lá trước đúng khi đây là một số nguyên vòng. Với $k = q$ thì đó là $p$ vòng, một số nguyên, nên lá $n + q$ đứng trên lá $n$.

Bây giờ cho $k$ là một trong các số $1, 2, \dots, q - 1$ và giả sử $kp/q$ là số nguyên. Khi ấy $q$ là ước của $kp$. Vì $p$ và $q$ không có ước chung lớn hơn 1 nên $q$ phải là ước của $k$. Nhưng $k$ nhỏ hơn $q$ và lớn hơn không, nên điều đó không thể xảy ra. Không lá nào ở giữa đứng trên lá $n$.
:::

::: example ex:p1-04-oak-and-poplar (Một cành sồi và một cành dương)
Ở sồi, góc quay gần bằng $2/5$ vòng tròn, tức là $360 \times 2/5 = 144$ độ. Theo mệnh đề với $q = 5$, lá 6 đứng trên lá 1. Sợi chỉ từ lá 1 đến lá 6 đã đi quanh thân $5 \times 2/5 = 2$ lần.

Ở dương, góc quay gần bằng $3/8$, tức là $360 \times 3/8 = 135$ độ. Lá 9 đứng trên lá 1, sau $8 \times 3/8 = 3$ vòng.
:::

## Góc được đo, và nó dao động

Thân của một cành bị vặn một chút, và lá xoay trên cuống về phía ánh sáng. Vì thế hãy nhìn vào chỗ cuống đính vào thân, không nhìn vào phiến lá. Ở cải Arabidopsis, người ta đã đo góc giữa các cơ quan kế tiếp nhau trên nhiều thân. Giá trị trung bình là \ang{136} [@landrein2015]. Từng góc riêng nằm ở cả hai phía của giá trị ấy, và ở một số cây hai cơ quan còn đổi chỗ cho nhau trong thứ tự.

Hãy nhìn các góc của những trật tự xoắn thường gặp theo một hàng: \ang{144} cho 2/5, \ang{135} cho 3/8, \ang{138.5} cho 5/13. Chúng đến gần một góc không phải là phân số đơn giản, và mục sau bắt đầu từ góc ấy.

Một trật tự như thế có ích gì? Ý đầu tiên là ánh sáng, vì các lá nằm đúng trên nhau thì che nhau. Nhưng cuống lá có thể cong, lóng có thể dài, và ánh sáng còn đến từ bên cạnh. Các cây họ lúa với hai hàng lá vẫn sống tốt giữa nắng. Góc chính xác quan trọng đến đâu với cái cây thì chưa ai biết.

## Một chiếc lá mới tìm chỗ của nó như thế nào

Ở cái vòm, không ai đo góc. Vào thế kỉ mười chín, nhà thực vật học Wilhelm Hofmeister thấy rằng mỗi lá mới bắt đầu ở khoảng trống rộng nhất mà những lá vừa rồi để lại. Hơn một thế kỉ sau, Stéphane Douady và Yves Couder dựng một mô hình cho điều đó. Mỗi lá non ngăn các lá mới mọc gần nó, và tác động ấy yếu dần theo khoảng cách. Từ một quy tắc ấy sinh ra hai hàng, các cặp bắt chéo và các đường xoắn. Trật tự nào xuất hiện thì tuỳ vùng bị ngăn lớn đến đâu so với cỡ của cái vòm [@douady1992; @yonekura2019].

Trong cây, việc ngăn ấy được làm bằng [[auxin>|auxin]], và Tập P5 kể việc đó diễn ra ra sao.

::: check chk:p1-04-four-elevenths
Ở một cây, mỗi lá cách lá trước 4/11 vòng. Lá nào là lá đầu tiên đứng trên lá 3? Sợi chỉ đã đi quanh thân mấy lần?
:::
