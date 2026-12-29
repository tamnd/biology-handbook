---
title: Một vòng mang một gene
source: content/G2-molecular-biology/13-cutting-and-joining-dna/04-a-ring-that-carries-a-gene.md
source_hash: "c05d85f3"
translator: agent:g2-ch13
reviewed_by: ""
---

Hãy hình dung một đĩa thạch có thức ăn cho vi khuẩn và có hai kháng sinh, tetracycline và kanamycin. Bạn trải nhiều triệu tế bào lên đó. Sáng hôm sau có vài đốm trắng. Mỗi đốm là một đám tế bào sinh ra từ *một* tế bào, và tế bào duy nhất ấy chịu được cả hai thuốc.

Năm 1973, những đốm như thế cho Stanley Cohen, Annie Chang, Herbert Boyer và Robert Helling biết rằng họ đã nối được hai DNA và một vi khuẩn đang sao chép kết quả [@cohen1973]. Mục này giải thích vì sao những đốm trắng nói được nhiều đến thế.

## Những vòng nhỏ bên cạnh nhiễm sắc thể

Nhiễm sắc thể của *E. coli* là một vòng lớn. Nhiều vi khuẩn mang thêm những vòng DNA nhỏ bên cạnh nó.

::: definition def:g2-13-plasmid (Plasmid) {lean="none: a term of molecular biology"}
Một **plasmid** là một phân tử DNA trong tế bào, thường là một vòng nhỏ, tách rời nhiễm sắc thể và được sao chép riêng. Nó có một chỗ mà việc sao chép nó bắt đầu, gọi là *điểm khởi đầu sao chép*.
:::

Một plasmid được sao chép vì nó có điểm khởi đầu sao chép, và trên nó còn viết gì khác thì không quan trọng cho việc ấy. Vì thế một gene lạ trong vòng được sao chép cùng phần còn lại. Khi tế bào phân chia, các tế bào con cũng nhận được các vòng. Sau 30 lần nhân đôi, một tế bào đã thành $2^{30}$, khoảng một nghìn triệu tế bào, và mỗi tế bào mang gene lạ. Một phân tử nối vốn quá ít để nhìn thấy đã thành đủ để cân.

Người ta biết plasmid vì cái hại chúng gây ra trong bệnh viện. Một số plasmid mang những gene giúp tế bào chịu được một [[antibiotic>|kháng sinh]], một loại thuốc chống vi khuẩn, và chúng có thể chuyển từ tế bào này sang tế bào khác. Sự [[antibiotic-resistance>|kháng kháng sinh]] như thế nảy sinh và lan ra thế nào là một chủ đề của Tập B7. Ở đây chính những gene ấy giúp một việc: chúng làm cho tế bào có vòng *hiện ra*.

## Hai vòng thành một

Cohen và Chang có hai plasmid. pSC101 giúp tế bào sống với tetracycline, và EcoRI cắt nó một lần. pSC102 giúp tế bào sống với kanamycin, và EcoRI cắt nó thành ba đoạn [@cohen2013]. @fig:g2-13-two-resistances cho thấy người ta đã làm gì với chúng.

::: mechanism mech:g2-13-1973 (Thí nghiệm năm 1973)
1. Lấy hai plasmid. Một cái mang tính kháng tetracycline, cái kia mang tính kháng kanamycin.
2. Cắt cả hai bằng EcoRI. Bây giờ mọi đầu đều như nhau.
3. Trộn chúng và thêm DNA ligase. Một số vòng mới chứa đoạn của cả hai.
4. Đưa DNA tới các tế bào *E. coli* không có plasmid. Một số ít tế bào nhận một vòng. Việc nhận DNA trần gọi là [[bacterial-transformation>|biến nạp]].
5. Trải các tế bào lên thức ăn có cả hai thuốc. Chỉ tế bào có cả hai gene mới mọc thành một đốm.
6. Lấy các vòng ra khỏi tế bào của một đốm, lại cắt chúng bằng EcoRI, và xem các đoạn trên gel. Một vòng nối cho thấy các đoạn của cả bố lẫn mẹ.

::: figure fig:g2-13-two-resistances {fig=g2-13-two-resistances width=1 alt="Sáu khung. a: hai vòng, một vòng có một phần dày màu xanh và một vòng có một phần dày màu cam. b: cũng hai vòng ấy, đã mở thành hai cánh cung. c: một vòng lớn hơn có một phần xanh và một phần cam, với hai enzyme màu lục lam trên các mối nối. d: vòng lớn trước một tế bào hai đầu tròn, với một mũi tên đi vào tế bào. e: một đĩa tròn có sáu đốm nhỏ. f: một tấm gel ba làn: một vạch, một vạch khác, và cả hai vạch cùng nhau."}
Sáu bước. Xanh là tính kháng tetracycline, cam là tính kháng kanamycin. Hình vẽ đã được làm đơn giản: thật ra EcoRI cắt plasmid thứ hai thành ba đoạn, và chỉ cần đoạn có tính kháng. Không theo tỉ lệ.
:::
:::

Có thể bạn đã thấy lỗ hổng trong lập luận này. Một tế bào trên thức ăn có hai thuốc có thể mang *một* vòng nối. Nhưng nó cũng có thể mang hai vòng, mỗi loại một vòng, cái này vào sau cái kia. Các đốm trông như nhau.

::: evidence ev:g2-13-one-ring (Một vòng hay hai vòng?)
*Câu hỏi.* Các tế bào chịu được cả hai thuốc mang một vòng nối, hay mang cả hai vòng cũ?

*Phương pháp.* Cohen, Chang, Boyer và Helling cho tế bào cùng một hỗn hợp của hai plasmid ở ba trạng thái: không cắt, đã cắt, và đã cắt rồi thêm ligase. Họ đếm số tế bào chịu được một thuốc hoặc cả hai. Các con số ở đây lấy từ bằng sáng chế về phương pháp này, tính cho mỗi micrôgam DNA [@cohenboyer1980].

| DNA | Tetracycline | Kanamycin | Cả hai |
| --- | --- | --- | --- |
| Không cắt | 200 000 | 100 000 | 200 |
| Cắt bằng EcoRI | 10 000 | 1 100 | 70 |
| Cắt, rồi ligase | 12 000 | 1 300 | 570 |

*Đối chứng.* Hai hàng đầu. Khi không cắt, 200 tế bào nhận cả hai vòng. Con số này cho biết hai vòng cùng vào một tế bào thường xuyên đến đâu.

*Kết quả.* Ligase hầu như không đổi hai cột đầu. Ở cột cuối, nó nâng con số từ 70 lên 570, khoảng tám lần. Và một dòng tế bào có cả hai tính kháng chỉ mang *một* loại vòng, gọi là pSC105. Cắt lại, vòng ấy cho đoạn của pSC101 và một đoạn của pSC102.

*Loại trừ.* Rằng phần lớn các tế bào này mang hai vòng riêng. Một vòng chứa cả hai đoạn không thể sinh ra chỉ do việc nhận DNA.

*Còn bỏ ngỏ.* DNA từ một loại sinh vật khác có được sao chép như vậy không.
:::

Hãy đọc lại hàng giữa. Không có ligase, mà vẫn có 70 tế bào chịu được cả hai thuốc. Các đầu dính giữ nhau một thoáng dù không có ligase, và tế bào có ligase của riêng nó. Một hàng không bằng không chẳng phải là một sự cố cần giấu đi. Nó cho bạn biết các tế bào tự làm được gì.

## Một con ếch trong một vi khuẩn

Bước tiếp theo vượt qua một ranh giới. John Morrow, Cohen, Chang, Boyer, Goodman và Helling cắt DNA của loài ếch có vuốt *Xenopus laevis* bằng EcoRI. DNA ấy chứa các gene của [[ribosomal-rna|RNA ribosome]], loại RNA làm nên ribosome, và đến từ phòng thí nghiệm của Donald Brown. Họ nối các đoạn vào pSC101 và đưa cho *E. coli*. Vi khuẩn sao chép DNA ếch, hết thế hệ này đến thế hệ khác, và làm ra RNA từ nó [@morrow1974; @cohen2013].

Hãy nghĩ xem điều này có nghĩa gì. Các enzyme sao chép DNA của một vi khuẩn không hỏi DNA là của ai. Sự bắt cặp của các base ở ếch và ở vi khuẩn là như nhau. Vì thế *bất kì* gene nào lọt vừa vòng đều sao chép được theo cách này, và bốn hành động đã đủ: cắt, xếp, nối, sao chép. Đưa một đoạn DNA vào một vòng rồi nuôi một dòng tế bào từ một tế bào mang vòng ấy gọi là [[molecular-cloning>|tách dòng phân tử]]. Tập F7 có các phương pháp.

## Một vòng làm ra để dùng

Plasmid trong tự nhiên là những dụng cụ vướng víu. Vì thế năm 1977, Francisco Bolivar, Raymond Rodriguez, Boyer và các tác giả khác ghép một cái tốt hơn từ các đoạn của vài plasmid: pBR322 [@bolivar1977]. Nó là cái vòng trong câu đố của bạn. Trình tự của nó được biết tới chữ cuối cùng: 4 361 cặp base [@watsonn1988]. @fig:g2-13-pbr322-map là bản đồ của nó.

::: figure fig:g2-13-pbr322-map {fig=g2-13-pbr322-map width=1 alt="Bên trái, một vòng gồm hai mạch xám với 4 361 chữ. Một mũi tên dày màu xanh, tet, chạy theo chiều kim đồng hồ từ đỉnh tới một phần tư vòng. Một mũi tên ngắn màu lục lam, rop, nằm ở phía dưới. Một mũi tên dày màu cam, bla, chạy ngược chiều kim đồng hồ ở bên trái. Một vòng tròn nhỏ rỗng đánh dấu điểm khởi đầu sao chép. Tám vị trí cắt đứng quanh vòng: EcoRI ở 4 359 trên đỉnh, HindIII 29, BamHI 375, SalI 651, PvuII 2 066, NdeI 2 296, PstI 3 611, ScaI 3 846. Bên phải, một tấm gel ba làn: thước là DNA lambda, plasmid cắt bằng EcoRI có một vạch, và plasmid cắt bằng PstI, BamHI và PvuII có ba vạch."}
Plasmid pBR322, do một chương trình vẽ từ trình tự của nó [@enapbr322]. Con số cạnh mỗi enzyme là chữ cuối cùng trước chỗ cắt. *tet* và *bla* là các gene chống tetracycline và ampicillin, *rop* góp phần định số bản sao, và ori là điểm khởi đầu sao chép. Bên phải là độ dài các đoạn của nó trên gel, được tính ra chứ không phải chụp ảnh. P, B và V là PstI, BamHI và PvuII.
:::

Bạn đọc một bản đồ như thế như đọc một cái đồng hồ có 4 361 phút. Đỉnh là chữ số 1. Các gene là mũi tên, vì một gene được đọc theo một chiều: *tet* theo chiều kim đồng hồ, *bla* ngược lại. Mỗi enzyme trong tám enzyme trên bản đồ cắt vòng một lần. Điều này quan trọng. Một enzyme cắt một lần thì mở vòng ra, còn một enzyme cắt nhiều lần thì băm nó thành mảnh vụn.

Bản đồ còn cho thấy một mẹo với hai gene. BamHI cắt *bên trong* gene *tet*. Đặt một đoạn lạ vào đó, và gene bị đứt. Khi ấy tế bào sống với ampicillin nhưng chết với tetracycline.

::: example ex:g2-13-broken-by-a-guest (Tế bào nào mang đoạn lạ?)
Bạn mở pBR322 bằng BamHI, thêm các đoạn lạ có cùng kiểu đầu, nối, và đưa DNA tới những tế bào không có plasmid. Rồi bạn thử mỗi dòng tế bào với cả hai thuốc.

| Tế bào mang | Ampicillin | Tetracycline |
| --- | --- | --- |
| không có vòng | chết | chết |
| pBR322 đã tự khép lại | sống | sống |
| pBR322 có đoạn khách trong *tet* | sống | chết |

Trước hết giữ những gì sống với ampicillin: các tế bào này có một vòng. Rồi xem tế bào nào trong đó chết với tetracycline: chúng có đoạn khách. Muốn tìm lại một dòng đã chết, bạn phải có một bản của nó chưa từng gặp thuốc. Vì thế mỗi dòng được nuôi ở hai chỗ.
:::

::: check chk:g2-13-other-gene
Một đoạn lạ đi vào vị trí cắt của PstI. Bây giờ tế bào sống với thuốc nào, và chết với thuốc nào? Hãy dùng @fig:g2-13-pbr322-map.
:::

Việc như thế này thuộc về một phòng thí nghiệm có quy tắc, không thuộc về nhà bếp. Hai thí nghiệm trong kế hoạch của bộ sách dùng các ý này. Trong một câu lạc bộ ở trường, [[polymerase-chain-reaction>|PCR]] có thể sao chép một đoạn DNA giúp phân biệt loài này với loài khác. Và một chủng vô hại có thể nhận một plasmid, trong một phòng thí nghiệm được công nhận, với một giáo viên đã được đào tạo. Chúng tôi nêu tên chúng ở đây và không in bước nào. Đừng thử thay đổi bất cứ sinh vật nào ở nhà.
