---
title: Quần thể nhỏ mất độ đa dạng nhanh hơn
source: content/E1-evolution/07-chance/03-small-populations-lose-variety.md
source_hash: 8374f0d4
translator: agent:e1-ch07
reviewed_by: ""
---

Hãy lấy hai con ruồi từ một chai của Buri ở thế hệ 19 và nhìn mắt chúng. Nếu đó là một trong 58 chai kia, bạn biết câu trả lời trước khi nhìn: chúng giống nhau. Ở thế hệ 0, chai nào cũng chứa cả hai allele. Ruồi không tốt lên hay kém đi, nhưng chúng đã trở nên giống nhau hơn. Làm sao ta gắn một con số vào chữ "giống nhau hơn", và con số ấy thay đổi nhanh đến đâu?

## Một con số cho độ đa dạng

Hãy thò tay vào một chai và lấy ngẫu nhiên một bản sao của gene. Ghi lại nó là allele nào, bỏ nó trở lại, rồi lấy một bản sao lần nữa. Xác suất để hai bản sao khác nhau là bao nhiêu? Nếu mọi bản sao đều là cam, xác suất là 0. Nếu một nửa là cam và một nửa là trắng, xác suất là một nửa: dù lần đầu ra gì, lần thứ hai cho loại kia với xác suất 1/2.

Với một tỉ lệ $p$ bất kì, quy tắc bằng lời như sau. Hai bản sao khác nhau nếu bản thứ nhất thuộc biến thể của ta và bản thứ hai thì không, hoặc ngược lại. Trường hợp đầu có xác suất $p$ nhân $1-p$, và trường hợp sau có xác suất $1-p$ nhân $p$. Cộng lại
$$ H = 2p(1-p). $$ {#eq:e1-07-variety}
Trong chương này ta dùng $H$ làm thước đo độ đa dạng. Với $p = 0.2$ nó là $2 \times 0.2 \times 0.8 = 0.32$. Hai bản sao ngẫu nhiên khác nhau trong 32 trên 100 lần thử.

Con số này dễ hình dung và không quan tâm đến tên gọi. Nó lớn nhất ở $p = 1/2$ và giảm về 0 ở hai đầu, nơi chỉ còn một biến thể.

## Một thừa số cho mỗi thế hệ

Bây giờ hãy để một thế hệ trôi qua. Lấy hai bản sao ngẫu nhiên từ thế hệ *mới*, như trước. Làm sao chúng có thể không khác nhau dù thế hệ cũ có đa dạng? Có một cách mới. Bạn có thể đã lấy trúng cùng một bản sao hai lần. Với $N$ bản sao, việc này có xác suất 1 trên $N$, và khi đó hai lần lấy tất nhiên giống nhau. Trong mọi trường hợp còn lại, đó là hai bản sao riêng biệt, và bản gốc của chúng là hai lần bốc ngẫu nhiên từ thế hệ cũ. Hai bản gốc ấy khác nhau với xác suất cũ $H$. Vậy một phần $1/N$ của độ đa dạng mất đi, và phần còn lại ở lại.

::: proposition prop:e1-07-variety-falls (Độ đa dạng kì vọng giảm)
Mỗi bản sao trong $N$ bản sao của một gene ở thế hệ sau được bốc ngẫu nhiên từ các bản sao của thế hệ trước, và mỗi bản đã bốc được bỏ trở lại trước lần bốc tiếp theo. Không có chọn lọc, không có đột biến và không có di chuyển từ bên ngoài. Gọi $H$ là xác suất để hai bản sao ngẫu nhiên, bốc có bỏ trở lại, khác nhau lúc này. Khi đó giá trị kì vọng của xác suất này ở thế hệ sau là $(1 - 1/N)\,H$.
:::

::: proof
Xét thế hệ mới và bốc từ đó hai bản sao, có bỏ trở lại. Với xác suất $1/N$, lần bốc thứ hai trúng cùng bản sao với lần thứ nhất, và hai lần không khác nhau. Với xác suất $1 - 1/N$, hai lần bốc trúng hai bản sao khác nhau của thế hệ mới. Mỗi bản có bản gốc của riêng nó, được bốc ngẫu nhiên và độc lập từ thế hệ cũ. Vậy hai bản khác nhau với đúng xác suất để hai bản sao ngẫu nhiên của thế hệ cũ khác nhau, tức là $H$. Gộp lại, xác suất kì vọng ở thế hệ mới là $(1 - 1/N)\,H$.
:::

::: lean prop:e1-07-variety-falls
:::

Thế hệ tiếp theo nhân giá trị kì vọng với cùng thừa số ấy, dù thế hệ thứ nhất đạt độ đa dạng nào. Sau $t$ thế hệ, thừa số đã được dùng $t$ lần. Vậy với độ đa dạng $H_0$ lúc đầu, độ đa dạng kì vọng sau $t$ thế hệ là
$$ H_t = H_0 \left(1 - \frac{1}{N}\right)^t. $$ {#eq:e1-07-variety-falls}

::: example ex:e1-07-two-sizes (Hai mươi bản sao và một nghìn bản sao)
Cả hai quần thể bắt đầu với $p = 0.2$, nên $H_0 = 0.32$.

*Hai mươi bản sao.* Thừa số là $1 - 1/20 = 0.95$. Sau 20 thế hệ còn lại $0.95^{20} = 0.358$ của độ đa dạng, và $0.32 \times 0.358 = 0.115$.

*Một nghìn bản sao.* Thừa số là $1 - 1/1000 = 0.999$. Sau 20 thế hệ còn lại $0.999^{20} = 0.980$, và $0.32 \times 0.980 = 0.314$.

Quần thể nhỏ đã mất gần hai phần ba độ đa dạng, còn quần thể lớn mất 2 phần trăm. Quy tắc như nhau cho cả hai. Chỉ có $N$ khác nhau.
:::

Có một dạng ngắn mà bạn nhớ được trong đầu. Độ đa dạng giảm còn một nửa trong khoảng $0.7\,N$ thế hệ. Với 20 bản sao, đó là 14 thế hệ, và với 1 000 bản sao là khoảng 700 thế hệ. Trong phiêu bạt, thời gian được đo bằng kích thước của quần thể.

## Hai mươi đường đi cho mỗi kích thước

Quy tắc nói về trung bình trên nhiều quần thể. Một quần thể thì làm gì? Chương trình của chương này bốc hạt giúp bạn, và @fig:e1-07-twenty-paths cho thấy các đường đi của nó.

::: simulation sim:e1-07-drift-beads (Một cốc hạt, nhiều lần) {sim=drift-beads}
Mô phỏng `drift-beads` có một cốc $N$ hạt, trong đó tỉ lệ đỏ là 0,2. Nó bốc $N$ lần có bỏ trở lại, đổ hạt vào cốc mới theo các dòng ghi, và làm như vậy trong 100 thế hệ. Nó giữ 20 đường đi cho cốc 20 hạt và 20 đường đi cho cốc 1 000 hạt. Sau đó nó chạy cốc nhỏ 10 000 lần cho đến khi chỉ còn một màu. Phép kiểm tra: màu đỏ còn lại trong 0,2068 số lần chạy, và quy tắc của @sec:one-copy-takes-all nói 0,2.

Hãy thay đổi hai thứ. Với `-large 100`, các đường của cốc lớn toả rộng hơn. Với `-start 0.5`, màu đỏ thắng trong một nửa số lần chạy. Chương trình bỏ qua chọn lọc, đột biến và di chuyển giữa các quần thể. Số bản sao giữ nguyên mãi mãi, và mọi con bố mẹ chết khi con non ra đời.
:::

::: figure fig:e1-07-twenty-paths {fig=e1-07-twenty-paths width=1 alt="Hai đồ thị cạnh nhau, mỗi đồ thị vẽ tỉ lệ đỏ từ 0 đến 1 theo thế hệ từ 0 đến 100. Ô a, 20 bản sao: hai mươi đường gấp khúc bắt đầu ở 0,2 và nhảy rất mạnh. Mười tám đường kết thúc ở 0, phần lớn trong vòng hai mươi thế hệ, và hai đường leo lên 1. Ô b, 1 000 bản sao: hai mươi đường bắt đầu ở 0,2 và toả ra chậm như một chiếc quạt. Ở thế hệ 100 tất cả vẫn nằm giữa 0 và 1, từ 0,02 đến 0,61."}
Các đường đi mô phỏng của một biến thể trung tính có tỉ lệ 0,2 lúc đầu. (a) Hai mươi quần thể có 20 bản sao. Ở thế hệ 100, hai quần thể chỉ còn đỏ và 18 quần thể không còn đỏ. (b) Hai mươi quần thể có 1 000 bản sao. Cả 20 vẫn có hai biến thể. Không biến thể nào tốt hơn ở bất kì quần thể nào trong 40 quần thể này.
:::

Hãy nhìn đồ thị bên trái và lấy tay che tên của nó. Một đường leo từ 0,2 lên 1 trong 31 thế hệ. Trông như có gì đó đẩy nó lên. Không có gì cả. Ở đồ thị bên phải, cùng những quy tắc ấy cho một sự toả ra chậm, và sau 100 thế hệ quần thể nào cũng còn hạt đỏ.

@fig:e1-07-variety-falls đặt độ đa dạng trung bình cạnh công thức. Các điểm đến từ 10 000 cốc 20 hạt được mô phỏng, và đường cong là @eq:e1-07-variety-falls. Chúng khớp nhau. Đường trông như thẳng ở phía trên là công thức cho 1 000 bản sao.

::: figure fig:e1-07-variety-falls {fig=e1-07-variety-falls width=0.85 alt="Đồ thị xác suất để hai bản sao ngẫu nhiên khác nhau, từ 0 đến 0,35, theo thế hệ từ 0 đến 60. Đường cong cho 20 bản sao giảm từ 0,32 xuống 0,11 ở thế hệ 20 và xuống 0,015 ở thế hệ 60, và các điểm tròn nằm trên nó. Đường cho 1 000 bản sao chỉ giảm từ 0,32 xuống 0,30."}
Độ đa dạng trung bình ở một quần thể nhỏ và một quần thể lớn. Hai đường: quy tắc. Các điểm: trung bình của 10 000 quần thể mô phỏng có 20 bản sao. Độ đa dạng của quần thể nhỏ giảm một nửa sau mỗi khoảng 14 thế hệ.
:::

Ruồi có tuân theo quy tắc không? Một chai có 32 bản sao, và lúc đầu $H_0 = 0.5$. Quy tắc cho $0.5 \times (1 - 1/32)^{19} = 0.27$ sau 19 thế hệ. Theo bảng của Buri, trung bình trên mọi chai là 0,16. Độ đa dạng giảm theo cách mà quy tắc nói, nhưng nhanh hơn. Ruồi thật mất độ đa dạng như thể chúng ít hơn số con mà bạn đếm được. Hãy nhớ điều này; @sec:the-neck-of-the-bottle sẽ trở lại với nó.

## Tự tay làm

Bạn có thể thấy khác biệt giữa một quần thể nhỏ và một quần thể lớn trong khoảng một giờ, với hai cái cốc và một nắm hạt.

::: lab lab:e1-07-cup-of-beads (Phiêu bạt trong hai cái cốc) {kind=home kit=kitchen hazard=1 minutes=60 replicates=5 people=none control="the large cup, with the same start share and the same way to draw, so that only the number of beads differs"}
*Câu hỏi.* Một cốc 5 hạt có mất một trong hai màu sớm hơn một cốc 20 hạt không, khi không màu nào tốt hơn?

*Dự đoán của bạn.* Cả hai cốc bắt đầu với tỉ lệ đỏ 0,4. Sau năm thế hệ, trong năm cốc nhỏ có bao nhiêu cốc đã mất một màu? Trong năm cốc lớn thì bao nhiêu? Hãy viết cả hai con số ra.

::: safety
Hạt nhựa, hạt đậu và đồng xu có thể làm trẻ nhỏ hoặc vật nuôi bị hóc. Hãy làm trên bàn, đếm các hạt trước và sau khi làm, và để chúng xa trẻ dưới bốn tuổi. Đừng ăn hạt đậu đã dùng, vì đậu đỏ sống làm người ta bị bệnh.
:::

*Bạn cần.* Từ nhà bếp: hai cái cốc không nhìn xuyên qua được, giấy và bút. Thêm 20 hạt đỏ và 20 hạt trắng cùng cỡ. Hạt đậu khô hai màu cũng dùng được nếu sờ vào thấy giống nhau. Hai loại đồng xu cùng cỡ cũng vậy.

*Các bước.*

1. Cho 2 hạt đỏ và 3 hạt trắng vào cốc nhỏ. Tỉ lệ đỏ là 0,4.
2. Lắc cốc, nhìn đi chỗ khác và bốc một hạt. Ghi màu của nó, rồi *bỏ nó trở lại*. Làm như vậy 5 lần.
3. Đếm số dòng ghi đỏ. Đổ lại vào cốc đúng bấy nhiêu hạt đỏ, và thêm hạt trắng cho đủ 5. Đó là một thế hệ.
4. Làm tiếp trong năm thế hệ, hoặc đến khi mất một màu. Ghi thành một hàng của bảng.
5. Làm các bước 1 đến 4 năm lần. Như vậy bạn có năm quần thể nhỏ.
6. *Đối chứng.* Làm như thế với cốc lớn: 8 hạt đỏ và 12 hạt trắng, 20 lần bốc ở mỗi thế hệ, năm thế hệ, năm lần. Đây là phần dài nhất. Hai người có thể chia nhau, một người bốc và một người ghi.

| Cốc | Lượt | Lúc đầu | Thế hệ 1 | 2 | 3 | 4 | 5 | Mất một màu? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 hạt | 1 | 2 | | | | | | |
| 20 hạt | 1 | 8 | | | | | | |

*Phân tích.* Đổi mỗi số đếm thành tỉ lệ. Vẽ năm cốc nhỏ thành năm đường trên một đồ thị và năm cốc lớn trên một đồ thị khác, với tỉ lệ đỏ từ 0 đến 1. Với mỗi cốc, tính $2p(1-p)$ ở thế hệ 5, rồi lấy trung bình của năm cốc nhỏ và của năm cốc lớn. Quy tắc cho $0.48 \times 0.8^5 = 0.16$ với cốc nhỏ và $0.48 \times 0.95^5 = 0.37$ với cốc lớn. Trung bình của bạn sẽ khác các số này, vì năm cốc là ít.

*Điều gì có thể sai.* Hạt hai cỡ không được bốc như nhau, và khi đó bạn đã tạo ra chọn lọc mà không định làm. Một cốc không được lắc sẽ cho trúng cùng những hạt ấy hai lần. Nếu bạn quên bỏ hạt trở lại thì không có phiêu bạt nào cả. Nếu bạn nhìn vào cốc, bàn tay có thể giúp màu mà bạn thích.

*Dọn dẹp.* Đếm hạt cho vào túi, nhìn xuống gầm bàn, và rửa tay.

*Tiếp theo.* Hãy thêm chọn lọc. Mỗi lần bốc trúng hạt trắng, tung một đồng xu; nếu ngửa thì bỏ hạt lại mà không ghi, rồi bốc lại. Ở cốc nào màu tốt hơn thắng chắc hơn? @sec:chance-against-a-small-advantage có câu trả lời.
:::

Bạn nên chờ đợi điều gì? Với các kích thước này, quy tắc tính được chính xác. Sau năm thế hệ, khoảng 6 trong 10 cốc nhỏ đã mất một màu, còn với cốc lớn chỉ khoảng 1 trong 20 cốc. Với năm cốc mỗi loại, rất có thể bạn thấy 2 hoặc 4 cốc nhỏ thay vì 3.

::: check chk:e1-07-halving
Một quần thể cá có $N = 400$ bản sao của một gene ở mỗi thế hệ. Sau khoảng bao nhiêu thế hệ thì mất một nửa độ đa dạng kì vọng? Với $N = 40$ thì sao?
:::

::: check chk:e1-07-lab-mistake
Trong bài thực hành, một nhóm không bỏ hạt trở lại. Tỉ lệ đỏ của họ đứng yên ở 0,4 suốt cả năm thế hệ. Hãy giải thích vì sao.
:::
