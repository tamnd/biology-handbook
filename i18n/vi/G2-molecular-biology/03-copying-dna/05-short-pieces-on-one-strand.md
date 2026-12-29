---
title: Những đoạn ngắn trên một mạch
source: content/G2-molecular-biology/03-copying-dna/05-short-pieces-on-one-strand.md
source_hash: "cd69cdfc"
translator: agent:g2-ch03
reviewed_by: ""
---

Hãy kéo khoá áo khoác và nhìn con trượt. Nó mở hay đóng cả hai bên cùng lúc, và nó đi theo một chiều. Bây giờ nhìn lại những bức ảnh của Cairns. Ở đó cũng vậy, cả hai mạch của chuỗi xoắn cũ được chép ngay sau chỗ nó mở ra, và chỗ ấy tiến dần.

Thế mà hai mạch cũ chạy ngược chiều nhau, còn mạch mới chỉ dài ra ở đầu 3'. Trên một nhánh thì dễ. Mạch mới dài ra cùng chiều với chiều mở của khoá. Trên nhánh kia nó phải dài ra theo chiều *rời xa* chỗ mở. Làm sao nó theo kịp?

## Chỗ chuỗi xoắn mở ra

::: definition def:g2-03-replication-fork (Chạc tái bản) {lean="none: a place on a molecule, named by its shape"}
**Chạc tái bản** là chỗ chuỗi xoắn kép được mở ra và hai mạch của nó đang được sao chép. Nó có hình chữ Y và di chuyển dọc theo DNA.
:::

Một enzyme gọi là *helicase* ngồi ở chạc và đẩy hai mạch rời nhau. Nó trả công bằng ATP. Phía sau, những protein nhỏ phủ lên các mạch trần để chúng không khép lại.

@fig:g2-03-fork cho thấy nhánh thứ hai được chép thế nào. Nó được chép từng đoạn.

::: definition def:g2-03-leading-and-lagging (Mạch dẫn đầu và mạch đi sau) {lean="none: names for two new strands at a fork"}
**Mạch dẫn đầu** là mạch mới dài ra về phía chạc, thành một đoạn dài liền. **Mạch đi sau** là mạch mới được làm thành những đoạn ngắn. Mỗi đoạn dài ra theo chiều rời xa chạc.
:::

Ở một chạc đang chạy có năm việc diễn ra, lặp đi lặp lại:

1. **Mở.** Helicase đi tới và để trần cả hai mạch cũ.
2. **Dẫn đầu.** Trên một nhánh, một polymerase theo sát phía sau và gắn hết chữ này đến chữ khác vào cùng một đầu 3'.
3. **Bắt đầu lại.** Trên nhánh kia, một quãng mạch khuôn vừa được để trần. Primase viết một đoạn mồi mới lên đó, gần chạc.
4. **Lấp.** Một polymerase tiếp nhận đoạn mồi và kéo dài một đoạn theo chiều rời xa chạc, cho đến khi gặp đoạn đã làm trước đó.
5. **Nối.** RNA của đoạn cũ hơn được thay bằng DNA, và [[dna-ligase>|ligase]] nối kín khe. Lúc ấy đoạn kế tiếp đã bắt đầu.

::: figure fig:g2-03-fork {fig=g2-03-fork width=1 alt="Một chạc tái bản ở hai thời điểm. Chạc mở chuỗi xoắn kép cũ về phía phải. Trên nhánh dưới, một mạch mới dài liền dài ra sang phải, về phía chạc. Trên nhánh trên, mạch mới được làm thành các đoạn dài ra sang trái, rời xa chạc, mỗi đoạn bắt đầu từ một mẩu RNA ngắn. Một lát sau chạc đã sang phải thêm, mạch dưới dài hơn, thêm một đoạn đã bắt đầu gần chạc, và các đoạn cũ nhất đã được nối lại."}
Cùng một chạc ở hai thời điểm. RNA được vẽ bằng màu riêng ở chỗ mở đầu của mỗi đoạn.
:::

Hãy theo dõi một đoạn từ hình trên xuống hình dưới. Nó giữ nguyên chỗ trên DNA. Chính cái chạc rời xa nó.

::: definition def:g2-03-okazaki-fragment (Đoạn Okazaki) {lean="none: a piece of DNA named by how it is made"}
**Đoạn Okazaki** là một trong những đoạn DNA ngắn hợp thành mạch đi sau. Ở vi khuẩn nó dài từ 1 000 đến 2 000 nucleotide, ở nấm men và động vật khoảng 100 đến 200 [@smithwhitehouse2012].
:::

::: example ex:g2-03-count-fragments (Bao nhiêu đoạn?)
Hãy lấy \qty{1500}{nt} cho một đoạn ở *E. coli*. Hai chạc cùng nhau làm ra một mạch đi sau dài bằng cả nhiễm sắc thể. Vậy có $4639221/1500 = 3090$ đoạn trong một vòng sao chép.

Một chạc đi qua khoảng 970 cặp mỗi giây (bạn sẽ tính ra số này ở @sec:where-copying-begins). Vậy cứ $1500/970 = 1.55$ giây mỗi chạc lại bắt đầu một đoạn mới.
:::

## Bắt lấy chúng khi còn ngắn

Làm sao tìm được một thứ chỉ tồn tại vài giây? Reiji Okazaki, Tsuneko Okazaki và các cộng sự ở Nagoya đánh dấu DNA trong một thời gian ngắn rồi dừng tế bào ngay lập tức.

::: evidence ev:g2-03-pulse-and-direction (DNA mới có được làm từng đoạn không, và một đoạn dài ra ở đầu nào?)
*Câu hỏi.* DNA xuất hiện lúc đầu thành những mạch dài hay những đoạn ngắn? Và một đoạn mới dài ra ở đầu nào?

*Phương pháp.* *E. coli* nhận thymidine phóng xạ trong mười giây, ở 20 °C, khi tế bào làm việc chậm. Rồi mọi việc bị dừng lại bằng nước đá và chất độc. DNA được tách thành mạch đơn bằng kiềm và phân loại theo chiều dài trong máy li tâm [@okazaki1968]. Cho câu hỏi thứ hai, tế bào mang virus T4 nhận một nhãn phóng xạ trong nhiều phút và một nhãn khác, ³H, trong sáu giây cuối, ở 8 °C. Rồi một enzyme ăn mạch từ đầu 3' được thả vào các đoạn ngắn [@okazaki1969].

*Đối chứng.* Những tế bào khác cũng nhận nhãn mười giây, rồi thymidine thường trong hai hoặc hai mươi phút. Nếu các đoạn ngắn đang trên đường trở thành DNA dài, nhãn của chúng phải chuyển sang DNA dài.

*Kết quả.* Sau mười giây, nhãn nằm trong các đoạn dài 1 000 đến 2 000 nucleotide. Sau thức ăn thường, nó nằm trong các mạch dài [@okazaki2017]. Trong thí nghiệm thứ hai, enzyme giải phóng ³H ngay lập tức, trước phần lớn nhãn cũ hơn. Vậy những chữ trẻ nhất nằm ở đầu 3'.

*Loại trừ.* Một cách chép thành hai mạch liền không đứt, trong đó một mạch dài ra ở đầu 5'. Không cần enzyme nào cho việc ấy.

*Còn bỏ ngỏ.* Toàn bộ nhãn lúc đầu nằm trong các đoạn ngắn, chứ không phải một nửa như hình vẽ của chúng ta khiến bạn chờ đợi. Một phần câu trả lời đến sau. Tế bào cắt bỏ một số viên gạch sai ngay sau khi chép, và việc này làm mạch dẫn đầu đứt ở chỗ này chỗ kia.
:::

Thí nghiệm thứ ba lấy đi enzyme nối. Virus T4 mang ligase của riêng nó vào tế bào. Kazunori Sugimoto, Tsuneko Okazaki và Reiji Okazaki dùng một thể đột biến của virus có ligase hỏng khi ấm. Ở 30 °C các đoạn ngắn được nối lại. Ở 43 °C chúng chất đống [@sugimoto1968]. Vậy các đoạn ấy là những bước có thật trên đường đi, và ligase kết thúc bước ấy.

Một thể đột biến khác cho thấy công việc của [[dna-polymerase|DNA polymerase]] I. Paula De Lucia và John Cairns tìm được một thể đột biến *E. coli* có chưa đến một phần trăm hoạt tính thông thường của enzyme này, chính enzyme trong ống của Kornberg [@delucia1969]. Nó vẫn sống và vẫn sao chép DNA của mình. Nhưng các đoạn ngắn của nó nằm rời nhau lâu hơn. Vậy một enzyme khác, DNA polymerase III, sao chép nhiễm sắc thể, còn polymerase I lấy các đoạn mồi ra và lấp chỗ trống [@okazaki2017].

## Hai nhánh làm việc bên nhau

Cái tên "đi sau" gợi ra một mạch tụt lại rất xa. Không phải vậy. Lúc nào nó cũng chỉ chậm khoảng một đoạn, nghĩa là một hai giây. Trong tế bào, các polymerase của hai nhánh được giữ cạnh nhau gần chạc, và chúng đi cùng với chạc. Mạch khuôn của nhánh đi sau thòng ra thành một cái vòng, lớn dần theo từng đoạn và được thả ra khi đoạn ấy xong [@alberts2023]. Tập G9 sẽ tháo cỗ máy này ra.

::: pitfall pit:g2-03-both-five-to-three (Cả hai mạch mới đều dài ra từ 5' đến 3')
Lỗi hay gặp nhất trong bài thi là một mũi tên đặt nhầm đầu trên mạch đi sau. *Mỗi đoạn* có mũi tên ở đầu 3' và chỉ ra xa chạc. *Cả mạch* thì dài thêm về phía chạc, vì mỗi đoạn mới bắt đầu gần chạc hơn. Hãy vẽ mũi tên trên các đoạn, đừng vẽ trên cả mạch.
:::

::: check chk:g2-03-label-the-fork
Hãy vẽ một chạc mở về phía phải. Mạch cũ phía trên có đầu 5' ở bên trái. Mạch dẫn đầu nằm trên nhánh nào? Hãy ghi mọi đầu của cả hai mạch mới.
:::

::: check chk:g2-03-no-ligase
Một tế bào không có ligase hoạt động trong mười phút. Bạn thấy gì khi tách DNA mới của nó thành mạch đơn và xếp theo chiều dài? Mạch nào bị ảnh hưởng nhiều hơn?
:::

::: check chk:g2-03-longer-pulse
Vì sao lần đánh dấu đầu tiên kéo dài mười giây mà không phải mười phút? Sau mười phút bạn sẽ thấy gì?
:::
