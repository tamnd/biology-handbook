---
title: Những enzyme biết mã
source: content/G2-molecular-biology/08-translation/03-the-enzymes-that-know-the-code.md
source_hash: "c95f95d3"
translator: agent:g2-ch08
reviewed_by: ""
---

Đặt hai đĩa bột trắng lên bàn, valine và isoleucine. Bằng mắt bạn không phân biệt được. Trên giấy, chúng khác nhau một nguyên tử carbon và hai nguyên tử hydrogen, ở cuối một nhánh dầu ngắn. Một vi khuẩn đang lớn phân biệt chúng hàng nghìn lần mỗi giây, và nó hiếm khi nhầm. Nơi việc này diễn ra không phải là ribosome. Đó là một họ enzyme, và ở phần lớn sinh vật có một enzyme cho mỗi loại trong hai mươi amino acid.

::: definition def:g2-08-synthetase (Aminoacyl-tRNA synthetase) {lean="none: an enzyme named by its work"}
**Aminoacyl-tRNA synthetase** là enzyme nối một loại amino acid vào những tRNA mang anticodon dành cho nó.
:::

*Aminoacyl* là chữ mà nhà hoá học dùng cho một amino acid đã liên kết qua nhóm acid của nó. Enzyme cho glutamine gọi là glutaminyl-tRNA synthetase, và cứ thế cho cả hai mươi loại. Một tRNA đã có amino acid của mình gọi là tRNA đã nạp.

## Hai bước và một ATP

Trong nước, một acid và một alcohol không tự nối với nhau. Cân bằng nghiêng về phía hai phần rời. Vì vậy trước tiên enzyme tiêu một [[atp]]. Tập F3, phần chuyển nhóm acyl, đã cho thấy mẹo này: đặt một nhóm rời tốt lên carbon của nhóm acid.

1. *Hoạt hoá.* Nhóm acid của amino acid tấn công phosphate thứ nhất của ATP. Pyrophosphate rời đi, viết là $\mathrm{PP_i}$. Bây giờ amino acid nằm trên AMP.
2. *Trao tay.* Một nhóm OH ở đường của chữ A cuối cùng trên tRNA tấn công carbon của nhóm acid. AMP rời đi. Amino acid treo trên tRNA bằng một liên kết ester.

Trong một dòng:
$$ \text{amino acid} + \text{tRNA} + \mathrm{ATP} \longrightarrow \text{aminoacyl-tRNA} + \mathrm{AMP} + \mathrm{PP_i} $$

Một enzyme thứ hai cắt pyrophosphate làm đôi, nên đường về bị đóng. Tổng cộng hai liên kết phosphate giàu năng lượng được tiêu. Liên kết ester mới giữ đủ năng lượng để trả cho [[peptide-bond|liên kết peptide]] về sau. Ribosome sẽ không cần ATP cho bước ấy.

## Một enzyme đọc tRNA như thế nào

Amino acid vừa với một cái túi, như ở mọi enzyme. tRNA là phần khó hơn, vì mọi tRNA đều có cùng hình chữ L. Enzyme nhìn vào đâu?

Enzyme cho glutamine nằm dọc phía trong của chữ L và chạm cả hai đầu (@fig:g2-08-synthetase). Năm 1989, Mark Rould, John Perona, Dieter Söll và Thomas Steitz công bố cấu trúc của nó cùng với tRNA và ATP ở đúng chỗ [@rould1989]. Một đầu của protein giữ đầu nhận amino acid, sát bên ATP. Đầu kia nắm lấy anticodon. Nó bẻ cho vòng mở ra và kéo ba base C, U và G rời nhau, mỗi base vào một túi riêng [@rould1991].

::: figure fig:g2-08-synthetase {fig=g2-08-synthetase width=1 alt="Bên trái: một protein lớn màu nhạt, vẽ theo đường đi của chuỗi, nằm dọc phía trong của một tRNA hình chữ L, từ đầu nhận amino acid đến anticodon. Một ATP nhỏ nằm cạnh đầu 3 phẩy bị uốn cong. Anticodon CUG ở đầu dưới được giữ bởi đầu xa của protein, cách ATP 4,3 nanômét. Bên phải: hai bước. Một amino acid và ATP cho một amino acid trên AMP, và pyrophosphate rời đi. Rồi amino acid sang đầu của tRNA, và AMP rời đi."}
Trái: enzyme cho glutamine của *E. coli* với tRNA của nó và ATP, theo mục 1GTR [@rould1991]. Phải: điều xảy ra ở ATP. Enzyme cảm nhận cả hai đầu của chữ L cùng một lúc.
:::

Theo toạ độ, 31 trong 74 chữ nhìn thấy được nằm cách protein không quá \qty{0.4}{nm}. Đó là đầu của tRNA, thân nhận, một phần của nhánh trái và anticodon. ATP cách base giữa của anticodon \qty{4.3}{nm}. Vậy enzyme này chính là cuốn từ điển: một tay đặt trên từ, tay kia trên nghĩa của nó.

Không phải synthetase nào cũng đọc anticodon. Enzyme cho alanine nhìn vào chỗ khác, và người ta biết điều này nhờ một phép thử gọn gàng.

::: evidence ev:g2-08-one-pair (Điều gì làm cho một tRNA là tRNA của alanine?)
*Câu hỏi.* Những chữ nào báo cho enzyme của alanine rằng tRNA này đúng?

*Phương pháp.* Ya-Ming Hou và Paul Schimmel đổi các chữ của một tRNA alanine ở *E. coli* rồi thử trong tế bào và trong ống xem nó còn nhận alanine không [@hou1988].

*Đối chứng.* Các chữ bị đổi nằm ở nhiều chỗ của phân tử. Nhờ vậy nhóm thấy được thay đổi nào cũng gây hại, hay chỉ một thay đổi nhất định.

*Kết quả.* Một cặp trong thân nhận quyết định: G ở vị trí 3 với U ở vị trí 70. Khi cặp này bị thay, alanine không được nạp nữa. Rồi đến phép thử ngược. Họ đặt riêng cặp này vào tRNA cho cysteine và vào tRNA cho phenylalanine. Bây giờ cả hai đều nhận alanine.

*Loại trừ.* Ý tưởng rằng enzyme cần anticodon của alanine.

*Còn bỏ ngỏ.* Các enzyme khác tìm những dấu khác, mỗi amino acid một bộ. Không có quy tắc ngắn nào cho tất cả.
:::

Một tRNA có cặp này và có anticodon GAA sẽ đọc các codon của phenylalanine mà lại mang alanine. Một tế bào đầy tRNA ấy sẽ đặt alanine vào chỗ của phenylalanine. Mã sẽ là một mã khác.

## Hai cái sàng

Bây giờ trở lại với hai thứ bột. Một cái túi vừa với isoleucine thì hơi rộng cho valine. Valine nhỏ hơn lọt vào, bám kém hơn, và đôi khi bị nối vào tRNA. Một cái túi có thể ngăn thứ quá to. Nó khó ngăn được thứ quá nhỏ.

Enzyme cho isoleucine có một vị trí thứ hai (@fig:g2-08-double-sieve). Đó là một cái túi hẹp nhận valine và không có chỗ cho isoleucine. Thứ gì vừa vào đó thì bị cắt khỏi tRNA bằng nước. Năm 1998, Osamu Nureki, Shigeyuki Yokoyama và các cộng sự nhìn thấy cả hai vị trí trong tinh thể của enzyme với isoleucine và với valine. Cái sàng thứ nhất nằm trong phần chính của protein, cái thứ hai trong một phần nhô ra khỏi nó [@nureki1998].

::: figure fig:g2-08-double-sieve {fig=g2-08-double-sieve width=1 alt="Ba giai đoạn từ trái sang phải. Nhiều amino acid to nhỏ khác nhau đi đến. Cái túi thứ nhất nhận isoleucine và valine nhỏ hơn, và từ chối phenylalanine lớn hơn. Cái túi thứ hai hẹp hơn: valine đi vào và bị cắt ra bằng nước, isoleucine quá lớn nên ở lại trên tRNA. Ở bên phải, một tRNA mang isoleucine rời đi."}
Hai cái sàng của enzyme cho isoleucine. Cái thứ nhất ngăn thứ quá lớn. Cái thứ hai bắt thứ quá nhỏ.
:::

::: example ex:g2-08-two-sieves (Cái sàng thứ hai được lợi gì?)
Hãy lấy những con số tưởng tượng. Một enzyme nối 10 000 isoleucine và, do nhầm, 100 valine vào tRNA. Vị trí thứ hai cắt bỏ 98 trong 100 valine. Nó cũng cắt bỏ 200 isoleucine, vì không cái sàng nào hoàn hảo. Sản phẩm cuối sai bao nhiêu, và giá là bao nhiêu?

Sai lúc đầu: 100 trong 10 100, khoảng 1 trong 101.

Còn lại lúc cuối: $100 - 98 = 2$ valine và $10000 - 200 = 9800$ isoleucine. Sai 2 trong 9 802, tức 1 trong 4 901.

Lỗi hiếm đi $4901/101 = 48.5$ lần. Giá là một ATP cho mỗi amino acid bị cắt ra, ở đây là $98 + 200 = 298$ ATP cho 9 802 sản phẩm đúng và sai, tức 3 phần trăm.
:::

Việc trả năng lượng để nhìn lại lần thứ hai còn trở lại hai lần nữa: ở Chương 3, Sao chép DNA, và trên ribosome (@sec:a-ribosome-step-by-step). Trong tế bào, cả họ synthetase nạp sai một amino acid khoảng một lần trong 10 000 đến 100 000 lần [@zaher2009].

::: check chk:g2-08-poison
Một chất độc chặn synthetase cho isoleucine và không chặn gì khác. Các ribosome của tế bào dừng ở những codon nào trước? Chúng có đặt một amino acid khác vào đó không?
:::
